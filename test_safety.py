import pytest
from nexus_ai.tools import ToolRegistry
from nexus_ai.models import ToolSpec
from nexus_ai.audit import AuditLog


def test_unknown_tool_is_rejected():
    registry = ToolRegistry()
    with pytest.raises(PermissionError):
        registry.invoke("run_shell_command", {"command": "whoami"})


def test_allow_list_tool_runs():
    registry = ToolRegistry()
    result = registry.invoke("knowledge_lookup", {"topic": "solar energy"})
    assert "solar energy" in result


def test_audit_log_writes_event(tmp_path):
    path = tmp_path / "audit.jsonl"
    log = AuditLog(str(path))
    log.record("test_event", {"safe": True})
    assert path.exists()
    assert "test_event" in path.read_text(encoding="utf-8")
