import asyncio
from ..models.alert import Alert

class AlertManagementService:
    def __init__(self):
        self.alerts = []

    async def create_alert(self, event_id: int, rule_id: int, severity: str, message: str):
        alert = Alert(
            id=len(self.alerts)+1,
            event_id=event_id,
            rule_id=rule_id,
            severity=severity,
            message=message,
            timestamp="2024-01-01T00:00:00Z"
        )
        self.alerts.append(alert)

    async def get_all_alerts(self):
        return self.alerts

    async def get_alert(self, alert_id: int):
        for alert in self.alerts:
            if alert.id == alert_id:
                return alert
        return None

    async def acknowledge_alert(self, alert_id: int):
        alert = await self.get_alert(alert_id)
        if alert:
            alert.message += " (acknowledged)"
