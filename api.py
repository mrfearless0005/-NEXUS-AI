from fastapi import FastAPI, HTTPException
from .models import TaskRequest
from .orchestrator import Orchestrator

app = FastAPI(
    title="NEXUS AI",
    description="A safe multi-agent orchestration starter project.",
    version="0.1.0",
)
orchestrator = Orchestrator()


@app.get("/health")
def health():
    return {"status": "ok", "project": "NEXUS AI"}


@app.get("/tools")
def list_tools():
    return [spec.model_dump() for spec in orchestrator.tools.list_specs()]


@app.post("/tasks")
def create_task(request: TaskRequest):
    try:
        return orchestrator.run(request.goal)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
