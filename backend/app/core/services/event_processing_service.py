from typing import List
from ..models.models import Event, Alert
from .rule_engine import RuleEngine

class EventProcessingService:
    def __init__(self, rule_engine: RuleEngine):
        self.rule_engine = rule_engine

    def process_event(self, event: Event) -> List[Alert]:
        # In a real system, you would persist the event to a time‑series DB
        # and then run the rule engine.
        alerts = self.rule_engine.evaluate(event)
        # Persist alerts (placeholder)
        for alert in alerts:
            print(f"[ALERT] {alert.id} – {alert.severity}")
        return alerts
