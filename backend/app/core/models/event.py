from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class Event(BaseModel):
    id: Optional[int] = None
    source: str
    type: str
    payload: dict
    timestamp: datetime = datetime.utcnow()

    class Config:
        orm_mode = True
