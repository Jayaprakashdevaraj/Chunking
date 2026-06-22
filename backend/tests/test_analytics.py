import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from fastapi.testclient import TestClient
from app.main import app as fastapi_app


def test_analytics_log_and_metrics():
    with TestClient(fastapi_app) as client:
        resp = client.post('/api/analytics/log', json={'event_type': 'test_event', 'user_id': 'u1', 'metadata': {'k': 'v'}})
        assert resp.status_code == 200
        data = resp.json()
        assert data.get('event_type') == 'test_event'

        m = client.get('/api/analytics/metrics')
        assert m.status_code == 200
        metrics = m.json()
        assert metrics.get('test_event', 0) >= 1

        events = client.get('/api/analytics/events')
        assert events.status_code == 200
        assert len(events.json()) >= 1
