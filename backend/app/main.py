# app/main.py
from fastapi import FastAPI
from app.api import events, rules, alerts, users
from app.core.services import event_processing_service, rule_engine, alert_management_service

app = FastAPI(title="Threat Detection System API")

# Include routers
app.include_router(events.router, prefix="/api/events", tags=["events"])
app.include_router(rules.router, prefix="/api/rules", tags=["rules"])
app.include_router(alerts.router, prefix="/api/alerts", tags=["alerts"])
app.include_router(users.router, prefix="/api/users", tags=["users"])

# Startup event to initialize services
@app.on_event("startup")
async def startup_event():
    await event_processing_service.initialize()
    await rule_engine.initialize()
    await alert_management_service.initialize()

# Shutdown event to clean up
@app.on_event("shutdown")
async def shutdown_event():
    await event_processing_service.shutdown()
    await rule_engine.shutdown()
    await alert_management_service.shutdown()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
