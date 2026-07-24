
from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    Boolean,
    Float,
    ForeignKey
)

from database import Base

class Crime(Base):
    __tablename__ = "crimes"

    # PostgreSQL Primary Key
    id = Column(Integer, primary_key=True, index=True)

    # Original CSV ID
    crime_id = Column(Integer, unique=True, index=True)
    case_number = Column(String)

    date = Column(DateTime)

    block = Column(String)

    iucr = Column(String)

    primary_type = Column(String)

    description = Column(String)

    location_description = Column(String)

    arrest = Column(Boolean)

    domestic = Column(Boolean)

    beat = Column(Integer)

    district = Column(Integer)

    fbi_code = Column(String)

    x_coordinate = Column(Float)

    y_coordinate = Column(Float)

    year = Column(Integer)

    updated_on = Column(DateTime)

    latitude = Column(Float)

    longitude = Column(Float)

    location = Column(String)

    month = Column(Integer)

    day = Column(Integer)

    hour = Column(Integer)

    weekday = Column(String)

    risk = Column(String)


class Suspect(Base):
    __tablename__ = "suspects"

    id = Column(Integer, primary_key=True, index=True)

    crime_id = Column(Integer, ForeignKey("crimes.crime_id"))

    suspect_name = Column(String)

    phone_number = Column(String)

    vehicle_number = Column(String)

    district = Column(String)

    crime_type = Column(String)

    latitude = Column(Float)

    longitude = Column(Float)

    modus_operandi = Column(String)




class Vehicle(Base):
    __tablename__ = "vehicles"

    id = Column(Integer, primary_key=True, index=True)

    crime_id = Column(Integer, ForeignKey("crimes.crime_id"))

    vehicle_number = Column(String)

    vehicle_type = Column(String)

    vehicle_color = Column(String)

    owner_name = Column(String)
