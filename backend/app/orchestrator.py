from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from .agent_runner import run_pipeline
import os
import celery_worker
from uuid import uuid4

router = APIRouter()


class OrchestrateIn(BaseModel):
    query: str
    top_k: Optional[int] = 5


@router.post("/run")
async def run_orchestrator(payload: OrchestrateIn):
    # use agent_runner to execute pipeline
    result = await run_pipeline(payload.query, top_k=payload.top_k)
    return result



@router.post("/dispatch")
async def dispatch_orchestrator(payload: OrchestrateIn):
    """Dispatch pipeline to Celery worker if available.

    If no broker is configured or dispatch fails, fall back to a local
    synchronous execution so the endpoint can be used without RabbitMQ.
    """
    broker = os.getenv('CELERY_BROKER')
    # If no broker is configured, run locally and return a pseudo-task id.
    if not broker:
        local_id = f"local-{uuid4().hex}"
        try:
            result = await run_pipeline(payload.query, top_k=payload.top_k)
            return {"task_id": local_id, "status": "completed", "result": result}
        except Exception as e:
            return {"task_id": local_id, "status": "error", "error": str(e)}

    # Try to dispatch to Celery; on failure, run locally as a fallback.
    try:
        task = celery_worker.run_agents.delay(payload.query, payload.top_k)
        return {"task_id": task.id}
    except Exception as e:
        local_id = f"local-{uuid4().hex}"
        try:
            result = await run_pipeline(payload.query, top_k=payload.top_k)
            return {"task_id": local_id, "status": "completed", "result": result, "fallback_error": str(e)}
        except Exception as e2:
            return {"task_id": local_id, "status": "error", "error": str(e2), "dispatch_error": str(e)}


@router.get("/status/{task_id}")
def orchestrator_status(task_id: str):
    """Check task status. For local tasks (ids starting with 'local-') this
    returns a completed status. For Celery-dispatched tasks, attempt to
    query the Celery backend if available.
    """
    if task_id.startswith("local-"):
        return {"task_id": task_id, "status": "completed", "result": None}

    try:
        # query Celery result backend
        from celery.result import AsyncResult

        async_result = AsyncResult(task_id, app=celery_worker.celery)
        return {"task_id": task_id, "status": async_result.status, "result": async_result.result}
    except Exception as e:
        return {"task_id": task_id, "status": "unknown", "error": str(e)}
