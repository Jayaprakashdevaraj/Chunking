import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from fastapi.testclient import TestClient
from app.main import app as fastapi_app


def test_rag_simple_flow():
    with TestClient(fastapi_app) as client:
        # index a chunk
        client.post('/api/search/index', json={'chunk_id': 'r1', 'text': 'RAG chunk about Python testing', 'metadata': {'title': 'python'}})
        resp = client.post('/api/rag/ask', json={'query': 'python testing', 'top_k': 2})
        assert resp.status_code == 200
        data = resp.json()
        assert 'answer' in data
        assert isinstance(data.get('sources'), list)
