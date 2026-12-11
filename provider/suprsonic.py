from typing import Any

from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError

from suprsonic_dify.client import KEY_URL, ApiError, SuprsonicClient, looks_like_key


class SuprsonicProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        api_key = str(credentials.get("api_key") or "").strip()
        if not looks_like_key(api_key):
            raise ToolProviderCredentialValidationError(
                f"This is not a Suprsonic API key. Keys start with omk_; create one at {KEY_URL}"
            )
        try:
            # Reads the key's account and credits: free, and never counted as a call.
            SuprsonicClient(api_key, timeout=20).account()
        except ApiError as exc:
            raise ToolProviderCredentialValidationError(str(exc)) from None
