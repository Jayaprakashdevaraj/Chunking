import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from fastapi.testclient import TestClient
from app.main import app as fastapi_app


def test_orchestrator_runs():
    with TestClient(fastapi_app) as client:
        # ensure there is a piece of content to retrieve
        client.post('/api/search/index', json={'chunk_id': 'o1', 'text': 'Orchestrator test content about AI agents', 'metadata': {'title': 'agents'}})
        resp = client.post('/api/orchestrator/run', json={'query': 'AI agents', 'top_k': 2})
        assert resp.status_code == 200
        data = resp.json()
        assert 'result' in data
        assert 'retrieval' in data
