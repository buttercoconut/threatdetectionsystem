# app/core/models/rule.py
from pydantic import BaseModel

class Rule(BaseModel):
    id: int
    name: str
    description: str | None
    condition: str
    severity: str
