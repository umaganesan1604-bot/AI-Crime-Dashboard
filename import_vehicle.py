import pandas as pd

from database import SessionLocal
from models import Vehicle

df = pd.read_csv("vehicle_data.csv")

db = SessionLocal()

for _, row in df.iterrows():

    vehicle = Vehicle(
        crime_id=row["Crime_ID"],
        vehicle_number=row["Vehicle_Number"],
        vehicle_type=row["Vehicle_Type"],
        vehicle_color=row["Vehicle_Color"],
        owner_name=row["Owner_Name"]
    )

    db.add(vehicle)

db.commit()
db.close()

print("✅ Vehicle data imported successfully!")