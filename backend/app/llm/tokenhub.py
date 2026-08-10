from collections.abc import AsyncIterator

import httpx


class TokenHubProvider:
    def __init__(self, api_key: str, base_url: str, model: str = "") -> None:
        self.api_key = api_key
        self.base_url = base_url.rstrip("/") if base_url else ""
        self.model = model

    def _missing_config_message(self, messages: list[dict[str, str]]) -> str:
        last_user_message = next((item["content"] for item in reversed(messages) if item.get("role") == "user"), "")
        return f"TokenHub provider is selected, but TOKENHUB_API_KEY or TOKENHUB_BASE_URL is missing. User message: {last_user_message}"

    def chat(self, messages: list[dict[str, str]]) -> str:
        if not self.api_key or not self.base_url:
            return self._missing_config_message(messages)
        response = httpx.post(
            f"{self.base_url}/chat/completions",
            headers={"Authorization": f"Bearer {self.api_key}"},
            json={"model": self.model, "messages": messages, "stream": False},
            timeout=60,
        )
        response.raise_for_status()
        payload = response.json()
        return payload["choices"][0]["message"]["content"]

    async def stream_chat(self, messages: list[dict[str, str]]) -> AsyncIterator[str]:
        if not self.api_key or not self.base_url:
            yield self._missing_config_message(messages)
            return
        async with httpx.AsyncClient(timeout=60) as client:
            async with client.stream(
                "POST",
                f"{self.base_url}/chat/completions",
                headers={"Authorization": f"Bearer {self.api_key}"},
                json={"model": self.model, "messages": messages, "stream": True},
            ) as response:
                response.raise_for_status()
                async for line in response.aiter_lines():
                    if not line.startswith("data: "):
                        continue
                    data = line.removeprefix("data: ").strip()
                    if data == "[DONE]":
                        break
                    yield data
