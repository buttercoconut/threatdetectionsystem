from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List

router = APIRouter()

# In-memory store for demo purposes
RULES_DB: List[dict] = []

class RuleIn(BaseModel):
    rule_id: str
    name: str
    condition: str  # simple string expression for demo
    action: str

class RuleOut(RuleIn):
    pass

@router.post("/", response_model=RuleOut)
async def create_rule(rule: RuleIn):
    RULES_DB.append(rule.dict())
    return rule

@router.get("/", response_model=List[RuleOut])
async def list_rules():
    return RULES_DB
