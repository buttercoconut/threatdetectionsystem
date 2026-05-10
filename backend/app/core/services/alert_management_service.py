from typing import List
from ..models.models import Alert

class AlertManagementService:
    def __init__(self):
        self.alerts: List[Alert] = []

    def create_alert(self, alert: Alert):
        self.alerts.append(alert)
        # In production, persist to DB and send notifications

    def list_alerts(self, severity: str = None) -> List[Alert]:
        if severity:
            return [a for a in self.alerts if a.severity == severity]
        return self.alerts
