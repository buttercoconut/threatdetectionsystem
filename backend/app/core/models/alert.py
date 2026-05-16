from pydantic import BaseModel
from typing import Optional

class Alert(BaseModel):
    id: Optional[int] = None
    event_id: int
    rule_id: int
    severity: str
    message: str
    timestamp: str

    class Config:
        orm_mode = True
