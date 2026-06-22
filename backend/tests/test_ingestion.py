import sys
import os
import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.main import app as fastapi_app
import app.db as db_module
from fastapi.testclient import TestClient


class FakeCollection:
    def __init__(self):
        self.last_inserted = None

    async def insert_one(self, doc):
        self.last_inserted = doc
        return type('R', (), {'inserted_id': 'fakeid'})()


class FakeDB:
    def __init__(self):
        self._cols = {}

    def __getitem__(self, name):
        if name not in self._cols:
            self._cols[name] = FakeCollection()
        return self._cols[name]


def test_website_ingest(monkeypatch):
    fake_db = FakeDB()
    monkeypatch.setattr(db_module, 'db', fake_db)
    with TestClient(fastapi_app) as client:
        resp = client.post('/api/ingestion/website', json={'url': 'https://example.com'})
    assert resp.status_code == 200
    data = resp.json()
    assert data['status'] == 'queued'
    docs_col = fake_db['documents']
    assert docs_col.last_inserted is not None
    assert docs_col.last_inserted['title'].rstrip('/') == 'https://example.com'


def test_upload_ingest(monkeypatch):
    fake_db = FakeDB()
    monkeypatch.setattr(db_module, 'db', fake_db)
    with TestClient(fastapi_app) as client:
        files = {'file': ('test.txt', b'hello world', 'text/plain')}
        resp = client.post('/api/ingestion/upload', files=files)
    assert resp.status_code == 200
    data = resp.json()
    assert data['status'] == 'uploaded'
    docs_col = fake_db['documents']
    assert docs_col.last_inserted is not None
    assert docs_col.last_inserted['title'] == 'test.txt'
