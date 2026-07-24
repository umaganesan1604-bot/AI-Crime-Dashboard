from fastapi import FastAPI

from database import engine
import models

from routes import crime
from routes.suspect import router as suspect_router

from routes.vehicle import router as vehicle_router
from routes.analytics import router as analytics_router
from routes.prediction import router as prediction_router

# Create database tables
models.Base.metadata.create_all(bind=engine)


app = FastAPI(title="AI Crime Dashboard API")


# Routers
app.include_router(crime.router)
app.include_router(suspect_router)

app.include_router(vehicle_router)
app.include_router(analytics_router)
app.include_router(prediction_router)

@app.get("/")
def home():
    return {
        "message": "AI Crime Dashboard Backend is Running"
    }