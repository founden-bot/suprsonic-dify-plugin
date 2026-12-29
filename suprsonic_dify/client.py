"""One HTTPS call to Suprsonic's API, with its errors worded for the person or model that made the call."""

from __future__ import annotations

import json
import urllib.error
import urllib.request
from typing import Any

from .version import VERSION

BASE_URL = "https://suprsonic.ai"
USER_AGENT = f"suprsonic-dify-plugin/{VERSION}"

# Where a key without credits is topped up: the key page opens Stripe Checkout for the $9 pack after sign-in, and the
# utm tags say the buyer came from this plugin.
TOP_UP_URL = "https://suprsonic.ai/get-api-key?buy_pack=starter_500&utm_source=dify&utm_medium=plugin&utm_campaign=out_of_credits"
KEY_URL = "https://suprsonic.ai/get-api-key?utm_source=dify&utm_medium=plugin&utm_campaign=api_key"


class ApiError(Exception):
    """A call Suprsonic refused or could not answer, as one sentence for the caller."""


def looks_like_key(key: str) -> bool:
    return key.startswith("omk_") and len(key) > 12


class SuprsonicClient:
    def __init__(self, api_key: str, timeout: float = 120.0) -> None:
        self.api_key = api_key.strip()
        self.timeout = timeout

    def _request(self, method: str, path: str, body: dict[str, Any] | None = None) -> dict[str, Any]:
        data = json.dumps(body).encode() if body is not None else None
        request = urllib.request.Request(
            BASE_URL + path,
            data=data,
            method=method,
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
                "Accept": "application/json",
                "User-Agent": USER_AGENT,
            },
        )
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                return json.loads(response.read() or b"{}")
        except urllib.error.HTTPError as exc:
            raise ApiError(_refusal(exc.code, exc.read())) from None
        except (urllib.error.URLError, TimeoutError) as exc:
            reason = getattr(exc, "reason", exc)
            raise ApiError(f"Suprsonic could not be reached ({reason}). Try again in a moment.") from None

    def account(self) -> dict[str, Any]:
        """The key's account and its credits. Free, and never counted as a call."""
        return self._request("GET", "/v1/account")

    def call(self, method: str, path: str, body: dict[str, Any]) -> dict[str, Any]:
        """One capability call: answers its `data`, or raises what the API said went wrong."""
        answer = self._request(method, path, body)
        if not answer.get("success", True):
            raise ApiError(_detail(answer.get("error")) or "Suprsonic could not answer this call.")
        return answer.get("data") if isinstance(answer.get("data"), dict) else {"result": answer.get("data")}


def _detail(error: Any) -> str:
    if not isinstance(error, dict):
        return str(error or "")
    title = str(error.get("title") or "").strip()
    detail = str(error.get("detail") or "").strip()
    return f"{title}: {detail}" if title and detail else title or detail


def _refusal(status: int, raw: bytes) -> str:
    try:
        body = json.loads(raw or b"{}")
        # A refusal before the call ran (the key, the credits, the rate limit) stands under `detail`.
        error = body.get("error") or body.get("detail")
    except (ValueError, AttributeError):
        error = None
    said = _detail(error)
    if status == 401:
        return f"Suprsonic did not accept this API key. Create one at {KEY_URL} and save it in the plugin's authorization."
    if status == 402:
        # The API's own words for the person, whose link opens the checkout without signing in, or asks them to confirm
        # their email when their free credits wait for that.
        told = error.get("tell_user") if isinstance(error, dict) else None
        return str(told) if told else (
            f"{said or 'This Suprsonic account is out of credits.'} "
            f"Add credits once, no subscription (packs from $9, valid for 12 months): {TOP_UP_URL}"
        )
    if status == 429:
        return said or "Suprsonic is rate limiting this key. Wait a few seconds and try again."
    return said or f"Suprsonic answered HTTP {status}."
