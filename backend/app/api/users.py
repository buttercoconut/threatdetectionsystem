# app/api/users.py
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from typing import List

router = APIRouter()

class UserCreateRequest(BaseModel):
    username: str
    password: str

class UserResponse(BaseModel):
    id: int
    username: str

# In-memory store for demo purposes
_users: List[UserResponse] = []

@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def create_user(user_req: UserCreateRequest):
    user = UserResponse(id=len(_users)+1, username=user_req.username)
    _users.append(user)
    return user

@router.get("/", response_model=List[UserResponse])
async def list_users():
    return _users
