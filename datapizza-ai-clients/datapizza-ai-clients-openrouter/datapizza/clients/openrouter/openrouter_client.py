from __future__ import annotations

import httpx

from datapizza.clients.openai_like import OpenAILikeClient
from datapizza.core.cache import Cache


class OpenRouterClient(OpenAILikeClient):
    """OpenRouter client using the OpenAI-compatible chat completions API."""

    def __init__(
        self,
        api_key: str,
        model: str = "openrouter/auto",
        system_prompt: str = "",
        temperature: float | None = None,
        cache: Cache | None = None,
        base_url: str | httpx.URL | None = "https://openrouter.ai/api/v1",
        referer: str | None = None,
        app_name: str | None = None,
        extra_headers: dict[str, str] | None = None,
    ):
        """Create a new OpenRouter client.

        Args:
            api_key: OpenRouter API key.
            model: Target model identifier from OpenRouter.
            system_prompt: System instructions sent with every request.
            temperature: Sampling temperature override.
            cache: Optional cache backend.
            base_url: Custom API base URL. Defaults to the OpenRouter endpoint.
            referer: Optional HTTP referer header value recommended by OpenRouter.
            app_name: Optional application name reported via ``X-Title`` header.
            extra_headers: Additional HTTP headers to include with every request.
        """

        headers: dict[str, str] = {}
        if referer:
            headers["HTTP-Referer"] = referer
        if app_name:
            headers["X-Title"] = app_name
        if extra_headers:
            headers.update(extra_headers)

        super().__init__(
            api_key=api_key,
            model=model,
            system_prompt=system_prompt,
            temperature=temperature,
            cache=cache,
            base_url=base_url,
            default_headers=headers or None,
        )
