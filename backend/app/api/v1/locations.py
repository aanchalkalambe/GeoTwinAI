from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.dependencies import get_db
from app.models.location import Location
from app.schemas.location import LocationCreate, LocationResponse

router = APIRouter()


@router.post("/", response_model=LocationResponse)
def create_location(
    location: LocationCreate,
    db: Session = Depends(get_db)
):
    db_location = Location(
        name=location.name,
        latitude=location.latitude,
        longitude=location.longitude,
        state=location.state,
        district=location.district,
        country=location.country
    )

    db.add(db_location)
    db.commit()
    db.refresh(db_location)

    return db_location


@router.get("/", response_model=list[LocationResponse])
def get_locations(
    db: Session = Depends(get_db)
):
    return db.query(Location).all()


@router.get("/{location_id}", response_model=LocationResponse)
def get_location(
    location_id: int,
    db: Session = Depends(get_db)
):
    return db.query(Location).filter(
        Location.id == location_id
    ).first()
    