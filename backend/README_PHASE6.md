# Phase 6 — Analytics & Governance

This phase introduces basic analytics collection and simple governance/policy endpoints.

What’s included
- `backend/app/analytics.py` — endpoints: `/api/analytics/log`, `/api/analytics/metrics`, `/api/analytics/events`.
- `backend/app/governance.py` — endpoints: `/api/governance/policies`, `/api/governance/evaluate`.
- In-memory fallbacks: both modules persist to memory when MongoDB is not available.

How to try locally

1. Start the backend:

```powershell
Set-Location 'C:\Gen AI\Enterprise-Chunking\backend'
python -m uvicorn app.main:app --reload --port 8000
```

2. Log an event and view metrics:

```powershell
Invoke-RestMethod -Uri 'http://127.0.0.1:8000/api/analytics/log' -Method Post -ContentType 'application/json' -Body '{"event_type":"test","user_id":"u1"}'
Invoke-RestMethod -Uri 'http://127.0.0.1:8000/api/analytics/metrics' -Method Get
```

3. Create a policy and evaluate:

```powershell
Invoke-RestMethod -Uri 'http://127.0.0.1:8000/api/governance/policies' -Method Post -ContentType 'application/json' -Body '{"name":"deny-all","rules":{"deny_all":true}}'
Invoke-RestMethod -Uri 'http://127.0.0.1:8000/api/governance/evaluate' -Method Post -ContentType 'application/json' -Body '{"subject":{"type":"doc","content":"x"}}'
```

Notes
- These are minimal, proof-of-concept implementations to enable analytics and governance workflows during development. For production, add authentication, storage, retention policies, query filters, and richer policy evaluation engines.
