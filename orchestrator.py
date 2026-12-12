from uuid import uuid4
from .agents import PlannerAgent, ResearchAgent, AnalystAgent, WriterAgent
from .audit import AuditLog
from .tools import ToolRegistry


class Orchestrator:
    def __init__(self, audit: AuditLog | None = None):
        self.tools = ToolRegistry()
        self.audit = audit or AuditLog()
        self.planner = PlannerAgent()
        self.researcher = ResearchAgent(self.tools)
        self.analyst = AnalystAgent()
        self.writer = WriterAgent()

    def run(self, goal: str) -> dict:
        task_id = str(uuid4())
        self.audit.record("task_started", {"task_id": task_id, "goal": goal})
        plan = self.planner.plan(goal)
        research = self.researcher.research(goal)
        analysis = self.analyst.analyze(research)
        result = self.writer.write(goal, research, analysis)
        self.audit.record("task_completed", {"task_id": task_id})
        return {
            "task_id": task_id,
            "status": "completed",
            "plan": plan,
            "result": result,
            "audit_events": 2,
        }
