# Phase 2 — Knowledge Processing

This phase adds ingestion endpoints, parser stubs, chunking utilities and a Celery worker for async processing.

How to try locally (requires Docker):

```bash
docker-compose up --build
```

APIs:
- `POST /api/ingestion/upload` - multipart file upload
- `POST /api/ingestion/website` - JSON body { "url": "https://..." }
- `POST /api/ingestion/confluence` - JSON body { "space": "...", "page_id": "..." }
