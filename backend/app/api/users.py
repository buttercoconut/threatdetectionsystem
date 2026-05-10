from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List

router = APIRouter()

# In-memory store for demo purposes
USERS_DB: List[dict] = []

class UserIn(BaseModel):
    user_id: str
    username: str
    role: str

class UserOut(UserIn):
    pass

@router.post("/", response_model=UserOut)
async def create_user(user: UserIn):
    USERS_DB.append(user.dict())
    return user

@router.get("/", response_model=List[UserOut])
async def list_users():
    return USERS_DB
