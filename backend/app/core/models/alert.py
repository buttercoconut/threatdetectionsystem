# app/core/models/alert.py
from pydantic import BaseModel
from datetime import datetime

class Alert(BaseModel):
    id: int
    rule_id: int
    event_id: int
    severity: str
    message: str
    timestamp: datetime
