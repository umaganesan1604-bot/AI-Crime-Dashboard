from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class CrimeBase(BaseModel):

    crime_id: Optional[int] = None

    case_number: Optional[str] = None

    date: Optional[datetime] = None

    block: Optional[str] = None

    iucr: Optional[str] = None

    primary_type: Optional[str] = None

    description: Optional[str] = None

    location_description: Optional[str] = None

    arrest: Optional[bool] = None

    domestic: Optional[bool] = None

    beat: Optional[int] = None

    district: Optional[int] = None

    fbi_code: Optional[str] = None

    x_coordinate: Optional[float] = None

    y_coordinate: Optional[float] = None

    year: Optional[int] = None

    updated_on: Optional[datetime] = None

    latitude: Optional[float] = None

    longitude: Optional[float] = None

    location: Optional[str] = None

    month: Optional[int] = None

    day: Optional[int] = None

    hour: Optional[int] = None

    weekday: Optional[str] = None

    risk: Optional[str] = None



class CrimeCreate(CrimeBase):
    pass



class CrimeResponse(CrimeBase):

    id: int

    class Config:
        from_attributes = True
# ---------------- SUSPECT ----------------

class SuspectBase(BaseModel):
    crime_id: int
    suspect_name: str
    phone_number: str
    vehicle_number: str
    district: str
    crime_type: str
    latitude: float
    longitude: float
    modus_operandi: str


class SuspectCreate(SuspectBase):
    pass


class SuspectResponse(SuspectBase):
    id: int

    class Config:
        from_attributes = True




# ---------------- VEHICLE ----------------

from pydantic import BaseModel

class VehicleBase(BaseModel):
    crime_id: int
    vehicle_number: str
    vehicle_type: str
    vehicle_color: str
    owner_name: str


class VehicleCreate(VehicleBase):
    pass


class VehicleResponse(VehicleBase):
    id: int

    class Config:
        from_attributes = True

class PredictionRequest(BaseModel):
    district: int
    month: int
    hour: int


class PredictionResponse(BaseModel):
    predicted_crime: str