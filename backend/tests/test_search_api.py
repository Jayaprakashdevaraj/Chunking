import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from fastapi.testclient import TestClient
from app.main import app as fastapi_app


def test_index_and_search(monkeypatch):
    # search router relies on in-memory default_store; no DB required
    with TestClient(fastapi_app) as client:
        resp = client.post('/api/search/index', json={'chunk_id': 'c1', 'text': 'hello world', 'metadata': {'title': 'hello'}})
        assert resp.status_code == 200
        resp2 = client.post('/api/search/semantic', json={'query': 'hello', 'top_k': 1})
        assert resp2.status_code == 200
        data = resp2.json()
        assert 'results' in data
        assert len(data['results']) >= 1
