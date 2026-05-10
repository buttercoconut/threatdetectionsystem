from .db import SessionLocal, Event, Rule, Alert
from sqlalchemy.orm import Session
from typing import List

# Event service
class EventService:
    def __init__(self, db: Session):
        self.db = db

    def create_event(self, event_data: dict) -> Event:
        event = Event(**event_data)
        self.db.add(event)
        self.db.commit()
        self.db.refresh(event)
        return event

    def get_all_events(self) -> List[Event]:
        return self.db.query(Event).all()

# Rule service
class RuleService:
    def __init__(self, db: Session):
        self.db = db

    def create_rule(self, rule_data: dict) -> Rule:
        rule = Rule(**rule_data)
        self.db.add(rule)
        self.db.commit()
        self.db.refresh(rule)
        return rule

    def get_all_rules(self) -> List[Rule]:
        return self.db.query(Rule).all()

# Alert service
class AlertService:
    def __init__(self, db: Session):
        self.db = db

    def create_alert(self, alert_data: dict) -> Alert:
        alert = Alert(**alert_data)
        self.db.add(alert)
        self.db.commit()
        self.db.refresh(alert)
        return alert

    def get_all_alerts(self) -> List[Alert]:
        return self.db.query(Alert).all()
