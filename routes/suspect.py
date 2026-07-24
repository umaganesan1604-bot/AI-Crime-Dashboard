from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

import crud
import schemas
from database import get_db


router = APIRouter(
    prefix="/suspects",
    tags=["Suspects"]
)


# GET all suspects
@router.get("/", response_model=List[schemas.SuspectResponse])
def get_all_suspects(db: Session = Depends(get_db)):
    return crud.get_suspects(db)


# GET single suspect
@router.get("/{suspect_id}", response_model=schemas.SuspectResponse)
def get_single_suspect(
    suspect_id: int,
    db: Session = Depends(get_db)
):
    suspect = crud.get_suspect(db, suspect_id)

    if not suspect:
        raise HTTPException(
            status_code=404,
            detail="Suspect not found"
        )

    return suspect


# POST a new suspect
@router.post("/", response_model=schemas.SuspectResponse)
def create_new_suspect(
    suspect: schemas.SuspectCreate,
    db: Session = Depends(get_db)
):
    return crud.create_suspect(db, suspect)


# PUT - Update suspect
@router.put("/{suspect_id}", response_model=schemas.SuspectResponse)
def update_existing_suspect(
    suspect_id: int,
    suspect: schemas.SuspectCreate,
    db: Session = Depends(get_db)
):
    updated_suspect = crud.update_suspect(
        db,
        suspect_id,
        suspect
    )

    if not updated_suspect:
        raise HTTPException(
            status_code=404,
            detail="Suspect not found"
        )

    return updated_suspect


# DELETE suspect
@router.delete("/{suspect_id}")
def delete_existing_suspect(
    suspect_id: int,
    db: Session = Depends(get_db)
):
    deleted_suspect = crud.delete_suspect(
        db,
        suspect_id
    )

    if not deleted_suspect:
        raise HTTPException(
            status_code=404,
            detail="Suspect not found"
        )

    return {
        "message": "Suspect deleted successfully"
    }
@router.get("/crime/{crime_id}")
def get_suspects_by_crime(
    crime_id: int,
    db: Session = Depends(get_db)
):

    suspects = db.query(models.Suspect).filter(
        models.Suspect.crime_id == crime_id
    ).all()

    return suspects