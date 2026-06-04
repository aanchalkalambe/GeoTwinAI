from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.dependencies import get_db
from app.models.location import Location
from app.models.climate_observation import ClimateObservation
from app.services.openmeteo_archive_service import (
    OpenMeteoArchiveService
)

router = APIRouter()


@router.post("/{location_id}")
def backfill_location(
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

    weather = (
        OpenMeteoArchiveService.fetch_historical_weather(
            latitude=location.latitude,
            longitude=location.longitude,
            start_date="2020-01-01",
            end_date="2025-12-31"
        )
    )

    daily = weather["daily"]

    inserted = 0

    for i in range(len(daily["time"])):

        observation = ClimateObservation(
            location_id=location.id,
            temperature=daily["temperature_2m_mean"][i],
            humidity=0.0,
            rainfall=daily["rain_sum"][i],
            wind_speed=daily["wind_speed_10m_max"][i],
            observed_at=datetime.fromisoformat(
                daily["time"][i]
            )
        )

        db.add(observation)
        inserted += 1

    db.commit()

    return {
        "location": location.name,
        "records_inserted": inserted
    }
    