from pydantic import BaseModel, EmailStr
from typing import Optional


class UserCreate(BaseModel):
    name: Optional[str] = None
    email: EmailStr
    password: str


class UserOut(BaseModel):
    id: Optional[str] = None
    name: Optional[str] = None
    email: EmailStr
    role: Optional[str] = "user"


class Token(BaseModel):
    access_token: str
    token_type: str
    refresh_token: Optional[str] = None


class RefreshToken(BaseModel):
    refresh_token: str
