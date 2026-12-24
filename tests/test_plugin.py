"""Loads the plugin as Dify does and checks every tool against the API registry; with SUPRSONIC_API_KEY set, also
calls each cheap tool on the live API through the plugin's own classes.

    cd integrations/dify/plugin && SUPRSONIC_API_KEY=omk_... python -m pytest tests -q
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import pytest
import yaml
from dify_plugin import Tool, ToolProvider
from dify_plugin.core.utils.class_loader import load_single_subclass_from_source
from dify_plugin.entities.tool import ToolConfiguration, ToolProviderConfiguration, ToolRuntime

PLUGIN = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PLUGIN))
os.chdir(PLUGIN)

from suprsonic_dify import runner  # noqa: E402
from suprsonic_dify.client import TOP_UP_URL, ApiError, SuprsonicClient, _refusal  # noqa: E402

PROVIDER = yaml.safe_load((PLUGIN / "provider" / "suprsonic.yaml").read_text())
TOOL_FILES = [PLUGIN / t for t in PROVIDER["tools"]]
KEY = os.environ.get("SUPRSONIC_API_KEY", "")


def load_tool(yaml_path: Path) -> tuple[dict, type[Tool]]:
    config = yaml.safe_load(yaml_path.read_text())
    ToolConfiguration(**config)
    source = config["extra"]["python"]["source"]
    module = source.removesuffix(".py").replace("/", ".")
    cls = load_single_subclass_from_source(module_name=module, script_path=str(PLUGIN / source), parent_type=Tool)
    return config, cls


def test_manifest_and_provider_parse():
    manifest = yaml.safe_load((PLUGIN / "manifest.yaml").read_text())
    assert manifest["author"] == PROVIDER["identity"]["author"] == "suprsonic"
    assert manifest["privacy"] == "PRIVACY.md" and (PLUGIN / "PRIVACY.md").exists()
    assert (PLUGIN / "_assets" / manifest["icon"]).exists()
    ToolProviderConfiguration(**{**PROVIDER, "tools": []})
    load_single_subclass_from_source(
        module_name="provider.suprsonic", script_path=str(PLUGIN / "provider" / "suprsonic.py"), parent_type=ToolProvider
    )


@pytest.mark.parametrize("path", TOOL_FILES, ids=lambda p: p.stem)
def test_tool_loads(path: Path):
    config, cls = load_tool(path)
    assert cls.path.startswith("/v1/") and config["identity"]["name"] == path.stem


def test_out_of_credits_links_the_pack():
    words = _refusal(402, json.dumps({"error": {"title": "Insufficient credits"}}).encode())
    assert TOP_UP_URL in words and "$9" in words


def test_out_of_credits_says_what_the_api_says_to_the_person():
    told = "Your Suprsonic account ran out of credits. $9 buys 500 credits once: https://suprsonic.ai/api/subscription/pack-pay/x"
    refusal = {"detail": {"title": "Insufficient Suprsonic API credits", "status": 402, "tell_user": told}}
    assert _refusal(402, json.dumps(refusal).encode()) == told


def test_a_refusal_before_the_call_keeps_its_reason():
    refusal = {"detail": {"title": "Rate limited", "detail": "10 calls a second"}}
    assert _refusal(429, json.dumps(refusal).encode()) == "Rate limited: 10 calls a second"
    assert "402" not in _refusal(500, b"[]")


def test_arguments_drop_empty_and_whole_numbers():
    assert runner.arguments({"a": "", "b": None, "c": 3.0, "d": " x "}) == {"c": 3, "d": "x"}


class FakeSession:
    pass


def run(tool: str, params: dict) -> list:
    _, cls = load_tool(PLUGIN / "tools" / f"{tool}.yaml")
    instance = cls(runtime=ToolRuntime(credentials={"api_key": KEY}, user_id="test", session_id="test"),
                   session=FakeSession())  # type: ignore[arg-type]
    return list(instance._invoke(params))


class Answers:
    """A client whose calls answer these in turn, and which counts them."""

    def __init__(self, *answers: dict):
        self.answers, self.asked = list(answers), []

    def call(self, method: str, path: str, body: dict) -> dict:
        self.asked.append(body)
        return self.answers.pop(0) if len(self.answers) > 1 else dict(self.answers[0])


def test_a_video_still_being_fetched_is_waited_for(monkeypatch):
    slept = []
    monkeypatch.setattr(runner.time, "sleep", slept.append)
    client = Answers({"status": "processing", "retry_after_seconds": 12}, {"status": "processing"}, {"transcript": "Hi."})
    body = {"audio_url": "https://www.youtube.com/watch?v=x"}
    assert runner.finished(client, "POST", "/v1/audio/transcribe", body) == {"transcript": "Hi."}
    assert slept == [12.0, 15.0] and client.asked == [body] * 3


def test_a_video_that_takes_too_long_says_to_run_it_again(monkeypatch):
    now = [0.0]
    monkeypatch.setattr(runner.time, "monotonic", lambda: now[0])
    monkeypatch.setattr(runner.time, "sleep", lambda s: now.__setitem__(0, now[0] + s))
    client = Answers({"status": "processing", "retry_after_seconds": 20})
    with pytest.raises(ApiError, match="Run this step again"):
        runner.finished(client, "POST", "/v1/audio/transcribe", {})
    assert now[0] <= runner.WAIT_SECONDS and len(client.asked) == 22


live = pytest.mark.skipif(not KEY, reason="SUPRSONIC_API_KEY not set")


@live
def test_live_key_check():
    assert "credits" in json.dumps(SuprsonicClient(KEY).account()).lower()


@live
def test_live_bad_key_is_refused():
    with pytest.raises(ApiError):
        SuprsonicClient("omk_not_a_real_key_000000").account()


@live
@pytest.mark.parametrize("tool,params,expect", [
    ("web_search", {"query": "Dify open source LLM app platform", "mode": "serp", "num_results": 3.0}, "text"),
    ("web_search", {"query": "coffee shops in Austin TX", "mode": "serp", "vertical": "maps"}, "text"),
    ("scrape_page", {"url": "https://example.com", "mode": "fast"}, "text"),
    ("verify_email", {"email": "support@suprsonic.ai"}, "json"),
    ("website_intel", {"domain": "dify.ai", "mode": "whois"}, "json"),
    ("screenshot", {"url": "https://example.com"}, "image"),
    ("generate_image", {"prompt": "A minimal blue circle on a white background", "image_size": "512px"}, "blob"),
    ("text_to_speech", {"text": "Hello from Suprsonic in Dify."}, "blob"),
    ("transcribe_audio", {"audio_url": "https://www.youtube.com/watch?v=jNQXAC9IVRw"}, "text"),
])
def test_live_tool(tool, params, expect):
    messages = run(tool, params)
    kinds = {m.type.value if hasattr(m.type, "value") else str(m.type) for m in messages}
    assert "json" in kinds and "variable" in kinds
    assert expect in kinds, (tool, kinds)
