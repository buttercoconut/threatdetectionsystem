from typing import List
from ..models.models import Event, Rule, Alert

class RuleEngine:
    """Simple rule engine that evaluates events against a list of rules.
    For demonstration purposes, conditions are evaluated using Python eval.
    In production, use a safe expression evaluator.
    """

    def __init__(self, rules: List[Rule]):
        self.rules = rules

    def evaluate(self, event: Event) -> List[Alert]:
        alerts: List[Alert] = []
        for rule in self.rules:
            if self._match(event, rule):
                alert = Alert(
                    id=f"{event.id}-{rule.id}",
                    event_id=event.id,
                    rule_id=rule.id,
                    severity=rule.severity,
                    timestamp=event.timestamp,
                    details={"event": event.dict(), "rule": rule.dict()},
                )
                alerts.append(alert)
        return alerts

    def _match(self, event: Event, rule: Rule) -> bool:
        for cond in rule.conditions:
            field = cond.get("field")
            op = cond.get("op")
            value = cond.get("value")
            event_value = getattr(event, field, None)
            if event_value is None:
                return False
            if not self._apply_op(event_value, op, value):
                return False
        return True

    def _apply_op(self, left, op: str, right) -> bool:
        if op == "eq":
            return left == right
        if op == "neq":
            return left != right
        if op == "gt":
            return left > right
        if op == "lt":
            return left < right
        if op == "contains":
            return right in left
        return False
