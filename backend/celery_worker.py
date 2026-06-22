from celery import Celery
import os

CELERY_BROKER = os.getenv('CELERY_BROKER', 'amqp://guest:guest@rabbitmq:5672//')
CELERY_BACKEND = os.getenv('CELERY_BACKEND', 'rpc://')

celery = Celery('worker', broker=CELERY_BROKER, backend=CELERY_BACKEND)


@celery.task
def process_document(document_id: str):
    # placeholder: pull document, parse, chunk, store chunks
    print('Processing document', document_id)


@celery.task(bind=True)
def run_agents(self, query: str, top_k: int = 5):
    """Run the agent pipeline in the worker process."""
    try:
        # import here to avoid heavy imports at module load time
        from app.agent_runner import run_pipeline_sync

        result = run_pipeline_sync(query, top_k=top_k)
        return {"status": "ok", "result": result}
    except Exception as e:
        return {"status": "error", "error": str(e)}
