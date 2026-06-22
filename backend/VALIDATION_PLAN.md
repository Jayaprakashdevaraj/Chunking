# Phase 2 Validation Plan

Manual steps to validate Phase 2 locally (Docker required):

1. Start stack

```powershell
Set-Location 'C:\Gen AI\Enterprise-Chunking'
docker compose up --build -d
```

2. Confirm backend is reachable:

```powershell
curl http://localhost:8000/openapi.json
```

3. Test ingestion endpoints:

```powershell
curl -H "Content-Type: application/json" -d '{"url":"https://example.com"}' http://localhost:8000/api/ingestion/website

curl -F "file=@C:\path\to\file.txt" http://localhost:8000/api/ingestion/upload
```

4. Check MongoDB for inserted document records (example using mongo client):

```powershell
docker exec -it <mongo-container> mongosh enterprise_chunking --eval "db.documents.find().pretty()"
```

5. Check RabbitMQ Management UI at http://localhost:15672 (default guest/guest)

6. Inspect Celery worker logs:

```powershell
docker logs <worker-container>
```

Unit tests (no Docker required):

```powershell
cd backend
pip install -r requirements.txt
pytest -q
```
