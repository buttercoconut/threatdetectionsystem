# app/api/events.py
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from typing import List
from app.core.models.event import Event
from app.core.services.event_processing_service import EventProcessingService

router = APIRouter()

class EventCreateRequest(BaseModel):
    source: str
    event_type: str
    payload: dict

class EventResponse(Event):
    pass

# Dependency injection
async def get_event_service() -> EventProcessingService:
    return EventProcessingService()

@router.post("/", response_model=EventResponse, status_code=status.HTTP_201_CREATED)
async def create_event(event_req: EventCreateRequest, service: EventProcessingService = Depends(get_event_service)):
    event = await service.process_event(event_req.source, event_req.event_type, event_req.payload)
    return event

@router.get("/", response_model=List[EventResponse])
async def list_events(service: EventProcessingService = Depends(get_event_service)):
    return await service.get_all_events()
