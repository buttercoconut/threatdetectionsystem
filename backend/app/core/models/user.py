from pydantic import BaseModel
from typing import Optional

class User(BaseModel):
    id: Optional[int] = None
    username: str
    hashed_password: str
    role: str

    class Config:
        orm_mode = True
