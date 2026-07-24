from sqlalchemy.orm import Session
import models
import schemas


def create_crime(db: Session, crime: CrimeCreate):

    db_crime = Crime(
        crime_id=crime.crime_id,
        case_number=crime.case_number,
        date=crime.date,
        block=crime.block,
        iucr=crime.iucr,
        primary_type=crime.primary_type,
        description=crime.description,
        location_description=crime.location_description,
        arrest=crime.arrest,
        domestic=crime.domestic,
        beat=crime.beat,
        district=crime.district,
        fbi_code=crime.fbi_code,
        x_coordinate=crime.x_coordinate,
        y_coordinate=crime.y_coordinate,
        year=crime.year,
        updated_on=crime.updated_on,
        latitude=crime.latitude,
        longitude=crime.longitude,
        location=crime.location,
        month=crime.month,
        day=crime.day,
        hour=crime.hour,
        weekday=crime.weekday,
        risk=crime.risk
    )

    db.add(db_crime)
    db.commit()
    db.refresh(db_crime)

    return db_crime



# Get all crimes
def get_crimes(db: Session):

    return db.query(Crime).all()



# Get crime by PostgreSQL id
def get_crime(db: Session, crime_id: int):

    return db.query(Crime).filter(
        Crime.id == crime_id
    ).first()



# Delete crime
def delete_crime(db: Session, crime_id: int):

    crime = db.query(Crime).filter(
        Crime.id == crime_id
    ).first()

    if crime:
        db.delete(crime)
        db.commit()

    return crime
# ---------------- SUSPECT ----------------

# =========================
# Suspect CRUD Operations
# =========================

def get_suspects(db: Session):
    return db.query(models.Suspect).all()


def get_suspect(db: Session, suspect_id: int):
    return db.query(models.Suspect).filter(
        models.Suspect.id == suspect_id
    ).first()


def create_suspect(db: Session, suspect: schemas.SuspectCreate):

    db_suspect = models.Suspect(
        crime_id=suspect.crime_id,
        suspect_name=suspect.suspect_name,
        phone_number=suspect.phone_number,
        vehicle_number=suspect.vehicle_number,
        district=suspect.district,
        crime_type=suspect.crime_type,
        latitude=suspect.latitude,
        longitude=suspect.longitude,
        modus_operandi=suspect.modus_operandi
    )

    db.add(db_suspect)
    db.commit()
    db.refresh(db_suspect)

    return db_suspect


def update_suspect(db: Session, suspect_id: int, suspect: schemas.SuspectCreate):

    db_suspect = db.query(models.Suspect).filter(
        models.Suspect.id == suspect_id
    ).first()

    if not db_suspect:
        return None

    db_suspect.crime_id = suspect.crime_id
    db_suspect.suspect_name = suspect.suspect_name
    db_suspect.phone_number = suspect.phone_number
    db_suspect.vehicle_number = suspect.vehicle_number
    db_suspect.district = suspect.district
    db_suspect.crime_type = suspect.crime_type
    db_suspect.latitude = suspect.latitude
    db_suspect.longitude = suspect.longitude
    db_suspect.modus_operandi = suspect.modus_operandi

    db.commit()
    db.refresh(db_suspect)

    return db_suspect


def delete_suspect(db: Session, suspect_id: int):

    db_suspect = db.query(models.Suspect).filter(
        models.Suspect.id == suspect_id
    ).first()

    if not db_suspect:
        return None

    db.delete(db_suspect)
    db.commit()

    return db_suspect
# ---------------- VEHICLE ----------------

# =========================
# VEHICLE CRUD
# =========================

def get_vehicles(db: Session):
    return db.query(models.Vehicle).all()


def create_vehicle(db: Session, vehicle: schemas.VehicleCreate):
    db_vehicle = models.Vehicle(**vehicle.model_dump())

    db.add(db_vehicle)
    db.commit()
    db.refresh(db_vehicle)

    return db_vehicle


def update_vehicle(db: Session, vehicle_id: int, vehicle: schemas.VehicleCreate):
    db_vehicle = db.query(models.Vehicle).filter(
        models.Vehicle.id == vehicle_id
    ).first()

    if not db_vehicle:
        return None

    db_vehicle.crime_id = vehicle.crime_id
    db_vehicle.vehicle_number = vehicle.vehicle_number
    db_vehicle.vehicle_type = vehicle.vehicle_type
    db_vehicle.vehicle_color = vehicle.vehicle_color
    db_vehicle.owner_name = vehicle.owner_name

    db.commit()
    db.refresh(db_vehicle)

    return db_vehicle


def delete_vehicle(db: Session, vehicle_id: int):
    db_vehicle = db.query(models.Vehicle).filter(
        models.Vehicle.id == vehicle_id
    ).first()

    if not db_vehicle:
        return None

    db.delete(db_vehicle)
    db.commit()

    return db_vehicle