# Phase 5 — Multi-Agent System

This phase introduces a simple multi-agent orchestration system.

Components
- `AgentBase`: abstract interface for agents (`backend/app/agents/base.py`).
- `RetrievalAgent`, `AnalysisAgent`, `SummarizerAgent`: basic agent implementations (`backend/app/agents/*`).
- `agent_runner`: `run_pipeline` async function and `run_pipeline_sync` wrapper (`backend/app/agent_runner.py`).
- `orchestrator` router: synchronous endpoint `/api/orchestrator/run` and `/api/orchestrator/dispatch` to queue Celery tasks (`backend/app/orchestrator.py`).
- `celery_worker.run_agents`: Celery task that executes the pipeline in a worker process (`backend/celery_worker.py`).

How to run locally (no Docker required)

1. Install backend deps and run tests:

```powershell
Set-Location 'C:\Gen AI\Enterprise-Chunking\backend'
python -m pip install -r requirements.txt
pytest -q
```

2. Start the FastAPI server (memory store):

```powershell
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

3. Use the orchestrator endpoint (synchronous):

```powershell
curl -X POST -H "Content-Type: application/json" -d '{"query":"AI agents","top_k":3}' http://localhost:8000/api/orchestrator/run
```

4. Dispatch to Celery worker (requires RabbitMQ and worker running):

```powershell
curl -X POST -H "Content-Type: application/json" -d '{"query":"AI agents","top_k":3}' http://localhost:8000/api/orchestrator/dispatch
```

5. Start celery worker (when using a broker):

```powershell
celery -A celery_worker.celery worker --loglevel=info
```

Notes and next steps
- Agents are simplistic by design; replace Analysis and Summarizer with LLM-backed implementations for richer behavior.
- Add orchestration policies, retries, and observability for production readiness.
