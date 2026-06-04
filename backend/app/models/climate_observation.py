# app/models/climate_observation.py

from datetime import datetime

from sqlalchemy import Float, ForeignKey, DateTime
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class ClimateObservation(Base):
    __tablename__ = "climate_observations"

    id: Mapped[int] = mapped_column(primary_key=True)

    location_id: Mapped[int] = mapped_column(
        ForeignKey("locations.id")
    )

    temperature: Mapped[float] = mapped_column(Float)

    humidity: Mapped[float] = mapped_column(Float)

    rainfall: Mapped[float] = mapped_column(Float)

    wind_speed: Mapped[float] = mapped_column(Float)

    observed_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow
    )