from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.dependencies import get_db
from app.models.location import Location
from app.models.climate_observation import ClimateObservation
from app.schemas.climate_observation import (
    ClimateObservationResponse
)
from app.services.openmeteo_service import OpenMeteoService

router = APIRouter()


@router.post(
    "/fetch/{location_id}",
    response_model=ClimateObservationResponse
)
def fetch_weather_for_location(
    location_id: int,
    db: Session = Depends(get_db)
):
    location = db.query(Location).filter(
        Location.id == location_id
    ).first()

    if not location:
        raise HTTPException(
            status_code=404,
            detail="Location not found"
        )

    weather = OpenMeteoService.fetch_current_weather(
        latitude=location.latitude,
        longitude=location.longitude
    )

    current = weather["current"]

    observation = ClimateObservation(
        location_id=location.id,
        temperature=current["temperature_2m"],
        humidity=current["relative_humidity_2m"],
        rainfall=0.0,
        wind_speed=current["wind_speed_10m"]
    )

    db.add(observation)
    db.commit()
    db.refresh(observation)

    return observation
