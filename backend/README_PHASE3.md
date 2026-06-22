# Phase 3 — Search Platform

This phase implements a minimal search platform scaffold:
- In-memory `VectorStore` for vector indexing and cosine search
- Deterministic local `embed_text` function for testing
- Search API endpoints: `/api/search/index`, `/api/search/semantic`, `/api/search/hybrid`, `/api/search/conversation`

How to run tests locally (backend):

```powershell
Set-Location 'C:\Gen AI\Enterprise-Chunking\backend'
python -m pip install -r requirements.txt
pytest -q
```

Quick manual test (after starting full stack):

```powershell
curl -X POST -H "Content-Type: application/json" -d '{"chunk_id":"c1","text":"hello world"}' http://localhost:8000/api/search/index
curl -X POST -H "Content-Type: application/json" -d '{"query":"hello","top_k":1}' http://localhost:8000/api/search/semantic
```
