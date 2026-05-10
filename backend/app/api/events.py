from fastapi import APIRouter, Depends
from typing import List
from ...core.models.models import Event, Alert
from ...core.services.event_processing_service import EventProcessingService
from ...core.services.alert_management_service import AlertManagementService

router = APIRouter(prefix="/events", tags=["events"])

# Dependency injection placeholders
rule_engine = None  # In real code, instantiate with actual rules
event_service = EventProcessingService(rule_engine)
alert_service = AlertManagementService()

@router.post("/ingest", response_model=List[Alert])
async def ingest_event(event: Event):
    alerts = event_service.process_event(event)
    for a in alerts:
        alert_service.create_alert(a)
    return alerts

@router.get("/alerts", response_model=List[Alert])
async def get_alerts(severity: str = None):
    return alert_service.list_alerts(severity)
