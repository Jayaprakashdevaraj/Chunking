from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional, Dict, Any, List
from .db import db as mongo_db
import os
from datetime import datetime
from uuid import uuid4

router = APIRouter()

_events: List[Dict[str, Any]] = []


class EventIn(BaseModel):
    event_type: str
    user_id: Optional[str] = None
    metadata: Optional[Dict[str, Any]] = None


@router.post("/log")
async def log_event(event: EventIn):
    obj = event.dict()
    obj["id"] = uuid4().hex
    obj["timestamp"] = datetime.utcnow().isoformat()

    # Try to persist to MongoDB when available; otherwise keep in-memory.
    if os.getenv("MONGODB_URL"):
        try:
            await mongo_db.analytics.insert_one(obj)
            return obj
        except Exception:
            _events.append(obj)
            return obj

    _events.append(obj)
    return obj


@router.get("/metrics")
async def metrics():
    # Return simple counts per event_type
    events = []
    if os.getenv("MONGODB_URL"):
        try:
            cursor = mongo_db.analytics.find()
            events = await cursor.to_list(length=1000)
        except Exception:
            events = _events
    else:
        events = _events

    counts: Dict[str, int] = {}
    for e in events:
        et = e.get("event_type")
        counts[et] = counts.get(et, 0) + 1
    return counts


@router.get("/events")
async def list_events(limit: int = 50):
    if os.getenv("MONGODB_URL"):
        try:
            cursor = mongo_db.analytics.find().sort("timestamp", -1).limit(limit)
            events = await cursor.to_list(length=limit)
            return events
        except Exception:
            return list(reversed(_events))[:limit]

    return list(reversed(_events))[:limit]
