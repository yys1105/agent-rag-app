from dataclasses import dataclass
from typing import Callable

from app.tools.calculator_tool import calculate_expression
from app.tools.time_tool import get_current_time


@dataclass(frozen=True, slots=True)
class ToolDefinition:
    name: str
    description: str
    invoke: Callable[[str], str]


def get_tool_registry() -> list[ToolDefinition]:
    return [
        ToolDefinition("get_current_time", "Return the current local time in ISO format.", lambda _: get_current_time()),
        ToolDefinition("calculate_expression", "Evaluate a safe arithmetic expression.", calculate_expression),
    ]
