from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List

router = APIRouter()

# In-memory store for demo purposes
ALERTS_DB: List[dict] = []

class AlertIn(BaseModel):
    alert_id: str
    event_id: str
    rule_id: str
    severity: int
    message: str

class AlertOut(AlertIn):
    pass

@router.post("/", response_model=AlertOut)
async def create_alert(alert: AlertIn):
    ALERTS_DB.append(alert.dict())
    return alert

@router.get("/", response_model=List[AlertOut])
async def list_alerts():
    return ALERTS_DB
