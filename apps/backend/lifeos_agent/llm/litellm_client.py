from collections.abc import AsyncIterator
from typing import Any


class LiteLLMClient:
    """Small wrapper around LiteLLM. Implementation lands in backend phase 1."""

    def __init__(self, model: str) -> None:
        self.model = model

    async def complete(self, messages: list[dict[str, Any]], tools: list[dict[str, Any]] | None = None) -> dict[str, Any]:
        raise NotImplementedError

    async def stream(self, messages: list[dict[str, Any]], tools: list[dict[str, Any]] | None = None) -> AsyncIterator[dict[str, Any]]:
        raise NotImplementedError

