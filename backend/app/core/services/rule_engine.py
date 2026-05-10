# app/core/services/rule_engine.py
import asyncio
from typing import List
from app.core.models.event import Event
from app.core.models.rule import Rule

# Simple in-memory rule store for demo
_rules: List[Rule] = []

class RuleEngine:
    async def initialize(self):
        # Load rules from DB or config in real implementation
        pass

    async def shutdown(self):
        pass

    async def evaluate(self, event: Event) -> List[Rule]:
        # Very naive evaluation: if event_type matches rule.condition
        matched = []
        for rule in _rules:
            if rule.condition == event.event_type:
                matched.append(rule)
        return matched

    async def add_rule(self, rule: Rule):
        _rules.append(rule)
