from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional, Dict, Any, List
from .db import db as mongo_db
import os
from uuid import uuid4
from datetime import datetime

router = APIRouter()

_policies: List[Dict[str, Any]] = []


class PolicyIn(BaseModel):
    name: str
    description: Optional[str] = None
    rules: Dict[str, Any] = {}


class EvaluateIn(BaseModel):
    subject: Dict[str, Any]
    policy_id: Optional[str] = None


@router.post("/policies")
async def create_policy(payload: PolicyIn):
    obj = payload.dict()
    obj["id"] = uuid4().hex
    obj["created_at"] = datetime.utcnow().isoformat()

    if os.getenv("MONGODB_URL"):
        try:
            await mongo_db.policies.insert_one(obj)
            return obj
        except Exception:
            _policies.append(obj)
            return obj

    _policies.append(obj)
    return obj


@router.get("/policies")
async def list_policies():
    if os.getenv("MONGODB_URL"):
        try:
            cursor = mongo_db.policies.find()
            return await cursor.to_list(length=1000)
        except Exception:
            return _policies

    return _policies


@router.post("/evaluate")
async def evaluate(payload: EvaluateIn):
    # Very small proof-of-concept policy evaluator.
    policies = []
    if payload.policy_id:
        if os.getenv("MONGODB_URL"):
            try:
                doc = await mongo_db.policies.find_one({"id": payload.policy_id})
                if doc:
                    policies = [doc]
            except Exception:
                policies = [p for p in _policies if p.get("id") == payload.policy_id]
        else:
            policies = [p for p in _policies if p.get("id") == payload.policy_id]
    else:
        if os.getenv("MONGODB_URL"):
            try:
                cursor = mongo_db.policies.find()
                policies = await cursor.to_list(length=1000)
            except Exception:
                policies = _policies
        else:
            policies = _policies

    # Evaluate simple rule: if any policy has rules.deny_all == True -> deny
    for p in policies:
        rules = p.get("rules", {}) or {}
        if rules.get("deny_all"):
            return {"allowed": False, "policy_id": p.get("id"), "reason": "deny_all"}

    return {"allowed": True}
