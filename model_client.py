"""Small OpenAI-compatible client for LM Studio."""

import os

from openai import APIConnectionError, APIStatusError, OpenAI


class ModelClientError(RuntimeError):
    """Raised when LM Studio cannot provide a usable model response."""


class ModelClient:
    def __init__(self, base_url=None, timeout=90):
        self.client = OpenAI(
            base_url=base_url or os.getenv("LM_STUDIO_BASE_URL", "http://127.0.0.1:1234/v1"),
            api_key=os.getenv("LM_STUDIO_API_KEY", "lm-studio"),
            timeout=timeout,
            max_retries=0,
        )

    def list_models(self):
        """Return model IDs reported by the server."""
        try:
            return [model.id for model in self.client.models.list().data]
        except (APIConnectionError, APIStatusError) as exc:
            raise ModelClientError(f"Could not list LM Studio models: {exc}") from exc

    def complete(self, prompt, model=None):
        """Send a prompt using the requested model or the first available model."""
        if not isinstance(prompt, str) or not prompt.strip():
            raise ValueError("prompt must be a non-empty string")

        try:
            model_id = model or next(
                (item for item in self.list_models() if "embed" not in item.lower()), None
            )
            if model_id is None:
                raise ModelClientError("LM Studio reported no chat-capable models")
            response = self.client.chat.completions.create(
                model=model_id,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=256,
            )
        except (APIConnectionError, APIStatusError) as exc:
            raise ModelClientError(f"LM Studio request failed: {exc}") from exc

        content = response.choices[0].message.content if response.choices else None
        if not isinstance(content, str) or not content.strip():
            raise ModelClientError("LM Studio returned an empty response")
        return content.strip()
