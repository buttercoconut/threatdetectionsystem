# app/api/rules.py
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from typing import List
from app.core.models.rule import Rule

router = APIRouter()

class RuleCreateRequest(BaseModel):
    name: str
    description: str | None = None
    condition: str  # simple expression string
    severity: str

class RuleResponse(Rule):
    pass

# In-memory store for demo purposes
_rules: List[Rule] = []

@router.post("/", response_model=RuleResponse, status_code=status.HTTP_201_CREATED)
async def create_rule(rule_req: RuleCreateRequest):
    rule = Rule(id=len(_rules)+1, **rule_req.dict())
    _rules.append(rule)
    return rule

@router.get("/", response_model=List[RuleResponse])
async def list_rules():
    return _rules
