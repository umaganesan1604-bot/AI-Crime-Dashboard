from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from database import get_db
import models

router = APIRouter(
    prefix="/analytics",
    tags=["Analytics"]
)


@router.get("/dashboard")
def dashboard_stats(db: Session = Depends(get_db)):

    total_crimes = db.query(models.Crime).count()

    total_suspects = db.query(models.Suspect).count()

    total_vehicles = db.query(models.Vehicle).count()

    high_risk_cases = db.query(models.Crime).filter(
        models.Crime.risk == "High"
    ).count()

@router.get("/crime-type")
def crime_type_stats(db: Session = Depends(get_db)):

    result = (
        db.query(
            models.Crime.primary_type,
            func.count(models.Crime.id)
        )
        .group_by(models.Crime.primary_type)
        .all()
    )

    return [
        {
            "crime_type": crime_type,
            "count": count
        }
        for crime_type, count in result
    ]

@router.get("/district")
def district_stats(db: Session = Depends(get_db)):

    result = (
        db.query(
            models.Crime.district,
            func.count(models.Crime.id)
        )
        .group_by(models.Crime.district)
        .order_by(models.Crime.district)
        .all()
    )

    return [
        {
            "district": district,
            "count": count
        }
        for district, count in result
    ]

@router.get("/month")
def month_stats(db: Session = Depends(get_db)):

    result = (
        db.query(
            models.Crime.month,
            func.count(models.Crime.id)
        )
        .group_by(models.Crime.month)
        .order_by(models.Crime.month)
        .all()
    )

    return [
        {
            "month": month,
            "count": count
        }
        for month, count in result
    ]

@router.get("/risk")
def risk_stats(db: Session = Depends(get_db)):

    result = (
        db.query(
            models.Crime.risk,
            func.count(models.Crime.id)
        )
        .group_by(models.Crime.risk)
        .all()
    )

    return [
        {
            "risk": risk,
            "count": count
        }
        for risk, count in result
    ]

@router.get("/heatmap")
def heatmap_data(db: Session = Depends(get_db)):

    crimes = db.query(models.Crime).all()

    return [
        {
            "crime_id": crime.crime_id,
            "latitude": crime.latitude,
            "longitude": crime.longitude,
            "crime_type": crime.primary_type,
            "risk": crime.risk,
            "district": crime.district,
            "year": crime.year
        }
        for crime in crimes
    ]

@router.get("/top-districts")
def top_districts(db: Session = Depends(get_db)):

    result = (
        db.query(
            models.Crime.district,
            func.count(models.Crime.id).label("total")
        )
        .group_by(models.Crime.district)
        .order_by(func.count(models.Crime.id).desc())
        .limit(5)
        .all()
    )

    return [
        {
            "district": district,
            "total_crimes": total
        }
        for district, total in result
    ]

@router.get("/crime-trend")
def crime_trend(db: Session = Depends(get_db)):

    result = (
        db.query(
            models.Crime.year,
            models.Crime.month,
            func.count(models.Crime.id).label("total")
        )
        .group_by(
            models.Crime.year,
            models.Crime.month
        )
        .order_by(
            models.Crime.year,
            models.Crime.month
        )
        .all()
    )

    return [
        {
            "year": year,
            "month": month,
            "total_crimes": total
        }
        for year, month, total in result
    ]

    return {
        "total_crimes": total_crimes,
        "total_suspects": total_suspects,
        "total_vehicles": total_vehicles,
        "high_risk_cases": high_risk_cases
    }