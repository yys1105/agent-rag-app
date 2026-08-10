from collections.abc import AsyncIterator
from typing import Protocol


class ChatProvider(Protocol):
    def chat(self, messages: list[dict[str, str]]) -> str:
        ...

    async def stream_chat(self, messages: list[dict[str, str]]) -> AsyncIterator[str]:
        ...
