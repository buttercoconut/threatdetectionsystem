# app/api/alerts.py
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from typing import List
from app.core.models.alert import Alert

router = APIRouter()

class AlertResponse(Alert):
    pass

# In-memory store for demo purposes
_alerts: List[Alert] = []

@router.get("/", response_model=List[AlertResponse])
async def list_alerts():
    return _alerts
