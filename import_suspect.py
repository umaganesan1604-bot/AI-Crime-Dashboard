import pandas as pd

from database import SessionLocal
from models import Suspect


df = pd.read_csv("suspect_data.csv")

db = SessionLocal()

for _, row in df.iterrows():

    suspect = Suspect(
        crime_id=row["Crime_ID"],
        suspect_name=row["Suspect"],
        phone_number=str(row["Phone_Number"]),
        vehicle_number=row["Vehicle_Number"],
        district=row["District"],
        crime_type=row["Crime_Type"],
        latitude=row["Latitude"],
        longitude=row["Longitude"],
        modus_operandi=row["Modus_Operandi"]
    )

    db.add(suspect)

db.commit()
db.close()

print("✅ Suspect data imported successfully!")