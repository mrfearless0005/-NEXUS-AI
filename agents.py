from .tools import ToolRegistry


class PlannerAgent:
    def plan(self, goal: str) -> list[str]:
        return [
            f"Clarify the objective: {goal}",
            "Gather relevant reference information",
            "Analyze the information and identify limitations",
            "Prepare a concise, actionable response",
        ]


class ResearchAgent:
    def __init__(self, tools: ToolRegistry):
        self.tools = tools

    def research(self, goal: str) -> str:
        return self.tools.invoke("knowledge_lookup", {"topic": goal})


class AnalystAgent:
    def analyze(self, research: str) -> str:
        return (
            "Analysis: the reference note provides a starting point, not verified "
            "evidence. Validate important claims against primary sources."
        )


class WriterAgent:
    def write(self, goal: str, research: str, analysis: str) -> str:
        return (
            f"## Response to: {goal}\n\n"
            f"{research}\n\n{analysis}\n\n"
            "### Suggested next step\nBreak the goal into measurable tasks and "
            "verify important information before acting."
        )
