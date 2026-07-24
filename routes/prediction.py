from fastapi import APIRouter
import pandas as pd
import joblib

from schemas import PredictionRequest, PredictionResponse

router = APIRouter(
    prefix="/prediction",
    tags=["AI Prediction"]
)

model = joblib.load("crime_model.pkl")
encoder = joblib.load("label_encoder.pkl")


@router.post("/", response_model=PredictionResponse)
def predict(data: PredictionRequest):

    sample = pd.DataFrame([{
        "District": data.district,
        "Month": data.month,
        "Hour": data.hour
    }])

    prediction = model.predict(sample)[0]

    crime = encoder.inverse_transform([prediction])[0]

    return PredictionResponse(
        predicted_crime=crime
    )