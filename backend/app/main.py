from fastapi import FastAPI
from .api import events, rules, alerts, users
from .core.services.event_processing_service import EventProcessingService

app = FastAPI(title="Threat Detection System API")

# Include routers
app.include_router(events.router, prefix="/events", tags=["events"])
app.include_router(rules.router, prefix="/rules", tags=["rules"])
app.include_router(alerts.router, prefix="/alerts", tags=["alerts"])
app.include_router(users.router, prefix="/users", tags=["users"])

# Background event processing service
event_service = EventProcessingService()

@app.on_event("startup")
async def startup_event():
    # Start background tasks, e.g., Kafka consumer
    await event_service.start()

@app.on_event("shutdown")
async def shutdown_event():
    await event_service.stop()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
