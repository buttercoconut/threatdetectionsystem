# app/core/services/alert_management_service.py
import asyncio
from datetime import datetime
from typing import List
from app.core.models.alert import Alert
from app.core.models.rule import Rule
from app.core.models.event import Event

# In-memory alert store for demo
_alerts: List[Alert] = []

class AlertManagementService:
    async def initialize(self):
        pass

    async def shutdown(self):
        pass

    async def create_alert(self, rule: Rule, event: Event):
        alert = Alert(
            id=len(_alerts)+1,
            rule_id=rule.id,
            event_id=event.id,
            severity=rule.severity,
            message=f"Rule {rule.name} triggered by event {event.event_type}",
            timestamp=datetime.utcnow(),
        )
        _alerts.append(alert)

    async def get_all_alerts(self) -> List[Alert]:
        return _alerts
