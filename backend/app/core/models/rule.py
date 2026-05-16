from pydantic import BaseModel
from typing import Optional

class Rule(BaseModel):
    id: Optional[int] = None
    name: str
    description: str
    condition: str  # simple python expression string
    severity: str  # e.g., "low", "medium", "high"
    active: bool = True

    class Config:
        orm_mode = True
