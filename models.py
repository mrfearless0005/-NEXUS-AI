from enum import Enum
from typing import Any
from pydantic import BaseModel, Field


class TaskRequest(BaseModel):
    goal: str = Field(min_length=8, max_length=2000)


class TaskResult(BaseModel):
    task_id: str
    status: str
    plan: list[str]
    result: str
    audit_events: int


class ToolSpec(BaseModel):
    name: str
    description: str
    requires_approval: bool = False


class ApprovalRequest(BaseModel):
    approved: bool
    reason: str | None = None


class ToolCall(BaseModel):
    name: str
    arguments: dict[str, Any] = Field(default_factory=dict)
