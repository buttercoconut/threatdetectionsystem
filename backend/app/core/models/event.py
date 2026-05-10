# app/core/models/event.py
from pydantic import BaseModel
from datetime import datetime
from typing import Dict

class Event(BaseModel):
    id: int
    source: str
    event_type: str
    payload: Dict
    timestamp: datetime
