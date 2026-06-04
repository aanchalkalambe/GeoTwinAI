# app/schemas/climate_observation.py

from datetime import datetime
from pydantic import BaseModel


class ClimateObservationCreate(BaseModel):
    location_id: int
    temperature: float
    humidity: float
    rainfall: float
    wind_speed: float


class ClimateObservationResponse(
    ClimateObservationCreate
):
    id: int
    observed_at: datetime

    class Config:
        from_attributes = True