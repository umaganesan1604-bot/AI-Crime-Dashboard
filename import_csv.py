import pandas as pd
from database import SessionLocal
from models import Crime


df = pd.read_csv("crime_data.csv")


db = SessionLocal()

df = df.head(1000)
for _, row in df.iterrows():

    crime = Crime(
        crime_id=row["ID"],
        case_number=row["Case Number"],
       date=pd.to_datetime(row["Date"], errors="coerce"),
        block=row["Block"],
        iucr=row["IUCR"],
        primary_type=row["Primary Type"],
        description=row["Description"],
        location_description=row["Location Description"],

        arrest=row["Arrest"],
        domestic=row["Domestic"],

        beat=row["Beat"],
        district=row["District"],

        fbi_code=row["FBI Code"],

        x_coordinate=row["X Coordinate"],
        y_coordinate=row["Y Coordinate"],

        year=row["Year"],

        updated_on=pd.to_datetime(row["Updated On"], errors="coerce"),

        latitude=row["Latitude"],
        longitude=row["Longitude"],

        location=row["Location"],

        month=row["Month"],
        day=row["Day"],
        hour=row["Hour"],

        weekday=row["Weekday"],

        risk=row["Risk"]
    )


    db.add(crime)


db.commit()
db.close()


print("Crime data imported successfully!")