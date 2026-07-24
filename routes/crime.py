from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

import crud
import schemas
from database import get_db


router = APIRouter(
    prefix="/crimes",
    tags=["Crimes"]
)


# Create Crime
@router.post("/", response_model=schemas.CrimeResponse)
def create_crime(
    crime: schemas.CrimeCreate,
    db: Session = Depends(get_db)
):

    return crud.create_crime(db, crime)



# Get all Crimes
@router.get("/", response_model=list[schemas.CrimeResponse])
def read_crimes(
    db: Session = Depends(get_db)
):

    return crud.get_crimes(db)



# Get single Crime
@router.get("/{id}", response_model=schemas.CrimeResponse)
def read_crime(
    id: int,
    db: Session = Depends(get_db)
):

    return crud.get_crime(db, id)



# Delete Crime
@router.delete("/{id}")
def remove_crime(
    id: int,
    db: Session = Depends(get_db)
):

    return crud.delete_crime(db, id)

@router.get("/{crime_id}")
def get_crime(crime_id: int, db: Session = Depends(get_db)):

    crime = db.query(models.Crime).filter(
        models.Crime.crime_id == crime_id
    ).first()

    if not crime:
        return {"message": "Crime not found"}

    return crime

@router.get("/district/{district}")
def get_crimes_by_district(
    district: int,
    db: Session = Depends(get_db)
):

    crimes = db.query(models.Crime).filter(
        models.Crime.district == district
    ).all()

    return crimes