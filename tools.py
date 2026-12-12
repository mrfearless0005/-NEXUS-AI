from dataclasses import dataclass
from typing import Callable, Any
from .models import ToolSpec


@dataclass
class Tool:
    spec: ToolSpec
    handler: Callable[[dict[str, Any]], str]


class ToolRegistry:
    """Explicit allow-list. There is intentionally no shell or eval tool."""

    def __init__(self):
        self._tools: dict[str, Tool] = {}
        self.register(
            ToolSpec(
                name="knowledge_lookup",
                description="Return a short built-in reference note for a topic.",
            ),
            self._knowledge_lookup,
        )
        self.register(
            ToolSpec(
                name="create_project_outline",
                description="Create a structured project outline from a topic.",
            ),
            self._create_project_outline,
        )

    def register(self, spec: ToolSpec, handler: Callable[[dict[str, Any]], str]) -> None:
        if spec.name in self._tools:
            raise ValueError(f"Tool already registered: {spec.name}")
        self._tools[spec.name] = Tool(spec=spec, handler=handler)

    def list_specs(self) -> list[ToolSpec]:
        return [tool.spec for tool in self._tools.values()]

    def invoke(self, name: str, arguments: dict[str, Any]) -> str:
        tool = self._tools.get(name)
        if tool is None:
            raise PermissionError(f"Tool is not allow-listed: {name}")
        return tool.handler(arguments)

    @staticmethod
    def _knowledge_lookup(arguments: dict[str, Any]) -> str:
        topic = str(arguments.get("topic", "general technology"))[:160]
        return (
            f"Reference note for {topic}: define the problem, identify reliable "
            "sources, compare alternatives, and document assumptions."
        )

    @staticmethod
    def _create_project_outline(arguments: dict[str, Any]) -> str:
        topic = str(arguments.get("topic", "new project"))[:160]
        return (
            f"Project outline for {topic}: 1) Problem statement 2) Requirements "
            "3) Architecture 4) Implementation 5) Testing 6) Documentation."
        )
