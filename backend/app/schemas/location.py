from pydantic import BaseModel


class LocationCreate(BaseModel):
    name: str
    latitude: float
    longitude: float
    state: str
    district: str
    country: str


class LocationResponse(LocationCreate):
    id: int

    class Config:
        from_attributes = True