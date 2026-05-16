from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from typing import List
from ..core.models.user import User
from ..core.services.user_service import UserService

router = APIRouter()

class UserCreateRequest(BaseModel):
    username: str
    password: str
    role: str

@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_user(user_req: UserCreateRequest, service: UserService = Depends(UserService)):
    user = await service.create_user(user_req.username, user_req.password, user_req.role)
    return {"message": "User created", "user_id": user.id}

@router.get("/", response_model=List[User])
async def list_users(service: UserService = Depends(UserService)):
    return await service.get_all_users()
