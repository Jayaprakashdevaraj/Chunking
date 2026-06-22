from typing import Optional
from bson import ObjectId
from . import auth
from .schemas import UserCreate


async def get_user_by_email(db, email: str) -> Optional[dict]:
    return await db["users"].find_one({"email": email})


async def create_user(db, user: UserCreate) -> dict:
    doc = {
        "name": user.name,
        "email": user.email,
        "hashed_password": auth.get_password_hash(user.password),
        "role": "user",
    }
    result = await db["users"].insert_one(doc)
    doc["_id"] = str(result.inserted_id)
    return {"id": doc["_id"], "name": doc["name"], "email": doc["email"], "role": doc["role"]}


async def authenticate_user(db, email: str, password: str) -> Optional[dict]:
    user = await get_user_by_email(db, email)
    if not user:
        return None
    if not auth.verify_password(password, user.get("hashed_password")):
        return None
    user["id"] = str(user.get("_id"))
    return user
