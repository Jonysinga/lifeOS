from dataclasses import dataclass
from typing import Any, Protocol


@dataclass(frozen=True)
class ToolSpec:
    name: str
    description: str
    schema: dict[str, Any]
    requires_confirmation: bool = False


class Tool(Protocol):
    spec: ToolSpec

    async def __call__(self, **kwargs: Any) -> Any:
        ...

