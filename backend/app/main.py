from fastapi import FastAPI
from .api.events import router as events_router

app = FastAPI(title="Threat Detection System API")
app.include_router(events_router)

# In a real project, you would add middleware, database init, logging, etc.
