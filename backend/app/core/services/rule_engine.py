import asyncio
from ..models.rule import Rule
from ..models.event import Event
from ..models.alert import Alert

class RuleEngine:
    def __init__(self):
        self.rules = []  # In-memory store; replace with DB in production

    async def add_rule(self, rule: Rule):
        rule.id = len(self.rules) + 1
        self.rules.append(rule)

    async def get_all_rules(self):
        return self.rules

    async def evaluate(self, event: Event):
        matched = []
        for rule in self.rules:
            if not rule.active:
                continue
            try:
                # Very simple eval; in production use a safe sandbox
                if eval(rule.condition, {"event": event}):
                    matched.append(rule)
            except Exception:
                continue
        return matched
