# app/core/services/event_processing_service.py
import asyncio
from datetime import datetime
from typing import List
from app.core.models.event import Event
from app.core.services.rule_engine import RuleEngine
from app.core.services.alert_management_service import AlertManagementService

class EventProcessingService:
    def __init__(self):
        self._events: List[Event] = []
        self.rule_engine = RuleEngine()
        self.alert_service = AlertManagementService()

    async def initialize(self):
        await self.rule_engine.initialize()
        await self.alert_service.initialize()

    async def shutdown(self):
        await self.rule_engine.shutdown()
        await self.alert_service.shutdown()

    async def process_event(self, source: str, event_type: str, payload: dict) -> Event:
        event = Event(
            id=len(self._events)+1,
            source=source,
            event_type=event_type,
            payload=payload,
            timestamp=datetime.utcnow(),
        )
        self._events.append(event)
        # Evaluate rules asynchronously
        asyncio.create_task(self._evaluate_rules(event))
        return event

    async def _evaluate_rules(self, event: Event):
        matched_rules = await self.rule_engine.evaluate(event)
        for rule in matched_rules:
            await self.alert_service.create_alert(rule, event)

    async def get_all_events(self) -> List[Event]:
        return self._events
