from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from typing import List
from ..core.models.event import Event
from ..core.services.event_processing_service import EventProcessingService

router = APIRouter()

# Dependency injection for event service
async def get_event_service() -> EventProcessingService:
    return EventProcessingService()

class EventCreateRequest(BaseModel):
    source: str
    type: str
    payload: dict

@router.post("/", status_code=status.HTTP_201_CREATED)
async def ingest_event(event_req: EventCreateRequest, service: EventProcessingService = Depends(get_event_service)):
    event = Event(**event_req.dict())
    await service.process_event(event)
    return {"message": "Event ingested", "event_id": event.id}

@router.get("/", response_model=List[Event])
async def list_events(service: EventProcessingService = Depends(get_event_service)):
    return await service.get_all_events()
