# NEXUS AI — Autonomous Multi-Agent Intelligence Platform

NEXUS AI is a safe, extensible multi-agent assistant starter project. It demonstrates agent orchestration, task planning, tool routing, audit logging, and human approval gates.

> **Safety by design:** NEXUS AI does not execute arbitrary shell commands, run untrusted code, exploit systems, or access accounts. Tools are allow-listed and sensitive actions require explicit human approval.

## Features
- Planner → researcher → analyst → writer workflow
- Typed task and agent models
- Allow-listed tool registry
- Human approval gate for actions marked `requires_approval`
- JSONL audit log
- FastAPI REST API and interactive Swagger docs
- Mock tools so the project runs without API keys
- Tests for approval and tool restrictions

## Architecture

```text
User request
    |
    v
Planner Agent
    |
    v
Research Agent ---> Allow-listed tools
    |
    v
Analysis Agent
    |
    v
Writer Agent
    |
    v
Final response + audit trail
```

## Quick start

### 1. Create an environment
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the API
```bash
uvicorn nexus_ai.api:app --reload
```

Open http://127.0.0.1:8000/docs.

### 4. Run a demo task
```bash
curl -X POST http://127.0.0.1:8000/tasks \
  -H "Content-Type: application/json" \
  -d '{"goal":"Explain how solar panels convert sunlight into electricity"}'
```

## Project structure
```text
nexus-ai/
├── nexus_ai/
│   ├── __init__.py
│   ├── agents.py
│   ├── api.py
│   ├── audit.py
│   ├── models.py
│   ├── orchestrator.py
│   └── tools.py
├── tests/
│   └── test_safety.py
├── .env.example
├── .gitignore
├── LICENSE
├── requirements.txt
└── README.md
```

## API
- `GET /health` — service status
- `GET /tools` — available allow-listed tools
- `POST /tasks` — submit a task
- `POST /approvals/{approval_id}` — approve or reject a pending action

## Extending it
1. Add a narrowly scoped tool in `nexus_ai/tools.py`.
2. Validate inputs with Pydantic.
3. Mark consequential actions `requires_approval=True`.
4. Add tests and document the tool.
5. Keep credentials in environment variables; never commit secrets.

## Roadmap
- [ ] Connect a model provider through a dedicated adapter
- [ ] Add persistent task storage
- [ ] Add a web research connector with source citations
- [ ] Add a React dashboard
- [ ] Add evaluation datasets and agent-quality metrics
- [ ] Add Docker deployment

## Contributing
Issues and pull requests are welcome. Please include tests for new tools and never add unrestricted command execution.

## License
MIT
