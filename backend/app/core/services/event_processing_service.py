import asyncio
from ..models.event import Event
from ..services.rule_engine import RuleEngine
from ..services.alert_management_service import AlertManagementService

class EventProcessingService:
    def __init__(self):
        self.rule_engine = RuleEngine()
        self.alert_service = AlertManagementService()
        self._running = False
        self._queue = asyncio.Queue()

    async def start(self):
        self._running = True
        # In a real system, start Kafka consumer here
        asyncio.create_task(self._consumer_loop())

    async def stop(self):
        self._running = False

    async def process_event(self, event: Event):
        # Put event into queue for async processing
        await self._queue.put(event)

    async def _consumer_loop(self):
        while self._running:
            event = await self._queue.get()
            # Evaluate against rules
            matching_rules = await self.rule_engine.evaluate(event)
            for rule in matching_rules:
                await self.alert_service.create_alert(event.id, rule.id, rule.severity, f"Rule {rule.name} triggered")

    async def get_all_events(self):
        # Placeholder: return empty list
        return []
