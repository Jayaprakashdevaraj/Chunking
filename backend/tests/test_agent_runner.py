import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.agent_runner import run_pipeline_sync
from fastapi.testclient import TestClient
from app.main import app as fastapi_app


def test_agent_runner_pipeline():
    with TestClient(fastapi_app) as client:
        client.post('/api/search/index', json={'chunk_id': 'ar1', 'text': 'Agent runner content about orchestration', 'metadata': {'title': 'orchestration'}})
        res = run_pipeline_sync('orchestration', top_k=1)
        assert 'result' in res
        assert 'retrieval' in res
