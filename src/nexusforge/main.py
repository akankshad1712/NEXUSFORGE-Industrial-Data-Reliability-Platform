from fastapi import FastAPI

from nexusforge.api.routes import router
from nexusforge.infrastructure.observability import configure_logging

configure_logging()
app = FastAPI(title="NEXUSFORGE", version="1.0.0", description="Industrial data reliability platform")
app.include_router(router)

@app.get("/health/live", tags=["health"])
async def liveness():
    return {"status": "alive"}

@app.get("/health/ready", tags=["health"])
async def readiness():
    # Replace with real DB/broker checks in deployment environments.
    return {"status": "ready", "dependencies": "not_probed_in_local_stub"}
