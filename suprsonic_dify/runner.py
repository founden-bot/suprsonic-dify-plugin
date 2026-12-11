"""The base class of every tool: one Suprsonic call, its errors worded for the caller, and the messages Dify gets.

Each tool file (written by integrations/dify/build.py from Suprsonic's API registry) names its capability's method and
path and how its answer reads as text. A call yields that text where the answer has one (a page's content, a written
answer, a transcript), any image or audio it made as a file, the whole answer as JSON, and one variable per top-level
field so workflow nodes can pick out a field.
"""

from __future__ import annotations

import base64
import json
from collections.abc import Generator, Mapping
from typing import Any, ClassVar

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from .client import ApiError, SuprsonicClient

# Base64 fields a capability answers with, and the file type each becomes.
MEDIA_FIELDS = {
    "b64_json": "image",
    "image_base64": "image",
    "audio_base64": "audio",
}
MIME = {
    "png": "image/png",
    "jpg": "image/jpeg",
    "jpeg": "image/jpeg",
    "webp": "image/webp",
    "mp3": "audio/mpeg",
    "wav": "audio/wav",
    "ogg": "audio/ogg",
}
# How many search results the text an agent reads lists.
TEXT_RESULTS = 10


class SuprsonicError(Exception):
    """What a tool call failed on, worded for the person or model that made the call."""


class SuprsonicTool(Tool):
    method: ClassVar[str] = "POST"
    path: ClassVar[str]
    # Which field of the answer is its text: "search" for the search answer or its results, a field name, or None.
    text: ClassVar[str | None] = None

    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        client = SuprsonicClient(str(self.runtime.credentials.get("api_key") or ""))
        try:
            data = client.call(self.method, self.path, arguments(tool_parameters))
        except ApiError as exc:
            raise SuprsonicError(str(exc)) from None

        for field, kind in MEDIA_FIELDS.items():
            encoded = data.pop(field, None)
            if isinstance(encoded, str) and encoded:
                yield self.create_blob_message(
                    base64.b64decode(encoded), meta={"mime_type": mime_type(data, kind)}
                )
        image_url = data.get("image_url")
        if isinstance(image_url, str) and image_url.startswith("https://"):
            yield self.create_image_message(image_url)

        words = as_text(self.text, data)
        if words:
            yield self.create_text_message(words)
        yield self.create_json_message(data)
        for name, value in data.items():
            yield self.create_variable_message(name, value)


def arguments(params: Mapping[str, Any]) -> dict[str, Any]:
    """Dify's parameters as the API takes them: empty ones left out, whole numbers sent as integers."""
    body: dict[str, Any] = {}
    for name, value in params.items():
        if value is None or (isinstance(value, str) and not value.strip()):
            continue
        if isinstance(value, float) and value.is_integer():
            value = int(value)
        body[name] = value.strip() if isinstance(value, str) else value
    return body


def mime_type(data: Mapping[str, Any], kind: str) -> str:
    declared = data.get("content_type")
    if isinstance(declared, str) and "/" in declared:
        return declared
    return MIME.get(str(data.get("format") or "").lower(), "image/png" if kind == "image" else "audio/mpeg")


def as_text(how: str | None, data: Mapping[str, Any]) -> str:
    if how == "search":
        return search_text(data)
    if how and isinstance(data.get(how), str):
        return str(data[how])
    return ""


def search_text(data: Mapping[str, Any]) -> str:
    """A search answer as an agent reads it: the written answer with its sources, or the numbered results."""
    lines: list[str] = []
    answer = data.get("answer")
    if isinstance(answer, str) and answer.strip():
        lines.append(answer.strip())
        sources = [c.get("url") for c in data.get("citations") or [] if isinstance(c, dict) and c.get("url")]
        if sources:
            lines.append("Sources: " + ", ".join(sources[:TEXT_RESULTS]))
    for i, item in enumerate((data.get("organic_results") or [])[:TEXT_RESULTS], 1):
        if not isinstance(item, dict):
            continue
        head = " | ".join(
            str(item[k]) for k in ("title", "url", "address", "price", "date") if item.get(k) not in (None, "")
        )
        snippet = item.get("snippet")
        lines.append(f"{i}. {head}" + (f"\n   {snippet}" if snippet else ""))
    return "\n".join(lines) or json.dumps(data, ensure_ascii=False)[:4000]
