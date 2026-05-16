from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from typing import List
from ..core.models.rule import Rule
from ..core.services.rule_engine import RuleEngine

router = APIRouter()

class RuleCreateRequest(BaseModel):
    name: str
    description: str
    condition: str  # simple expression, e.g., "event.type == 'login' and event.payload['success'] == False"

@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_rule(rule_req: RuleCreateRequest, engine: RuleEngine = Depends(RuleEngine)):
    rule = Rule(**rule_req.dict())
    await engine.add_rule(rule)
    return {"message": "Rule created", "rule_id": rule.id}

@router.get("/", response_model=List[Rule])
async def list_rules(engine: RuleEngine = Depends(RuleEngine)):
    return await engine.get_all_rules()
