import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from fastapi.testclient import TestClient
from app.main import app as fastapi_app


def test_governance_policy_create_and_evaluate():
    with TestClient(fastapi_app) as client:
        resp = client.post('/api/governance/policies', json={'name': 'deny-all', 'description': 'deny everything', 'rules': {'deny_all': True}})
        assert resp.status_code in (200, 201)
        policy = resp.json()
        assert policy.get('name') == 'deny-all'

        eval_resp = client.post('/api/governance/evaluate', json={'subject': {'type': 'doc', 'content': 'hello'}, 'policy_id': policy.get('id')})
        assert eval_resp.status_code == 200
        out = eval_resp.json()
        assert out.get('allowed') is False
