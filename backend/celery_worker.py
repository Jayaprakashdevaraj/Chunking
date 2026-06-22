from celery import Celery
import os

CELERY_BROKER = os.getenv('CELERY_BROKER', 'amqp://guest:guest@rabbitmq:5672//')
CELERY_BACKEND = os.getenv('CELERY_BACKEND', 'rpc://')

celery = Celery('worker', broker=CELERY_BROKER, backend=CELERY_BACKEND)


@celery.task
def process_document(document_id: str):
    # placeholder: pull document, parse, chunk, store chunks
    print('Processing document', document_id)
