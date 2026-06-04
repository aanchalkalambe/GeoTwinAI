from fastapi import FastAPI
from app.api.v1.climate_observations import router as climate_router
from app.api.v1.health import router as health_router
from app.api.v1.locations import router as locations_router
from app.api.v1.backfill import router as backfill_router

app = FastAPI(
    title="GeoTwinAI API",
    version="0.1.0"
)

app.include_router(
    health_router,
    prefix="/api/v1",
    tags=["Health"]
)

app.include_router(
    locations_router,
    prefix="/api/v1/locations",
    tags=["Locations"]
)

app.include_router(
    climate_router,
    prefix="/api/v1/climate-observations",
    tags=["Climate Observations"]
)

app.include_router(
    backfill_router,
    prefix="/api/v1/backfill",
    tags=["Backfill"]
)
