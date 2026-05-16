from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from typing import List
from ..core.models.alert import Alert
from ..core.services.alert_management_service import AlertManagementService

router = APIRouter()

@router.get("/", response_model=List[Alert])
async def list_alerts(service: AlertManagementService = Depends(AlertManagementService)):
    return await service.get_all_alerts()

@router.get("/{alert_id}", response_model=Alert)
async def get_alert(alert_id: int, service: AlertManagementService = Depends(AlertManagementService)):
    alert = await service.get_alert(alert_id)
    if not alert:
        raise HTTPException(status_code=404, detail="Alert not found")
    return alert

@router.post("/acknowledge/{alert_id}")
async def acknowledge_alert(alert_id: int, service: AlertManagementService = Depends(AlertManagementService)):
    await service.acknowledge_alert(alert_id)
    return {"message": "Alert acknowledged"}
