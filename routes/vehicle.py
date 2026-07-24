from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

import crud
import schemas
from database import get_db

router = APIRouter(
    prefix="/vehicles",
    tags=["Vehicles"]
)

# GET all vehicles
@router.get("/", response_model=List[schemas.VehicleResponse])
def get_all_vehicles(db: Session = Depends(get_db)):
    return crud.get_vehicles(db)


# POST a new vehicle
@router.post("/", response_model=schemas.VehicleResponse)
def create_vehicle(
    vehicle: schemas.VehicleCreate,
    db: Session = Depends(get_db)
):
    return crud.create_vehicle(db, vehicle)


# PUT - Update vehicle
@router.put("/{vehicle_id}", response_model=schemas.VehicleResponse)
def update_vehicle(
    vehicle_id: int,
    vehicle: schemas.VehicleCreate,
    db: Session = Depends(get_db)
):
    return crud.update_vehicle(db, vehicle_id, vehicle)


# DELETE vehicle
@router.delete("/{vehicle_id}")
def delete_vehicle(
    vehicle_id: int,
    db: Session = Depends(get_db)
):
    crud.delete_vehicle(db, vehicle_id)
    return {"message": "Vehicle deleted successfully"}

@router.get("/crime/{crime_id}")
def get_vehicle_by_crime(
    crime_id: int,
    db: Session = Depends(get_db)
):

    vehicles = db.query(models.Vehicle).filter(
        models.Vehicle.crime_id == crime_id
    ).all()

    return vehicles