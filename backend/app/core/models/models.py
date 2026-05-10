from pydantic import BaseModel, Field
from datetime import datetime
from typing import List, Optional

class Event(BaseModel):
    id: str = Field(..., description="Unique event identifier")
    source: str = Field(..., description="Source of the event (e.g., sensor, log file)")
    type: str = Field(..., description="Event type (e.g., login_attempt, file_access)")
    timestamp: datetime = Field(..., description="Event timestamp in UTC")
    payload: dict = Field(..., description="Raw event data")

class Rule(BaseModel):
    id: str = Field(..., description="Unique rule identifier")
    name: str = Field(..., description="Human‑readable rule name")
    description: Optional[str] = Field(None, description="Rule description")
    conditions: List[dict] = Field(..., description="List of condition dicts (e.g., {field: 'type', op: 'eq', value: 'login_attempt'})")
    severity: str = Field("medium", description="Severity level: low, medium, high, critical")
    actions: List[str] = Field(default_factory=list, description="Actions to take when rule matches (e.g., 'alert', 'block_ip')")

class Alert(BaseModel):
    id: str = Field(..., description="Unique alert identifier")
    event_id: str = Field(..., description="Associated event ID")
    rule_id: str = Field(..., description="Rule that triggered the alert")
    severity: str = Field(..., description="Severity level of the alert")
    timestamp: datetime = Field(..., description="Alert creation timestamp")
    details: dict = Field(..., description="Additional alert details")
