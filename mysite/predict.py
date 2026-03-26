from fastapi import APIRouter
from pydantic import BaseModel
import joblib
import pandas as pd

model = joblib.load('diabetes_model.pkl')
scaler = joblib.load('diabetes_scaler.pkl')

predict_router = APIRouter(prefix='/predict', tags=['Diabetes Predict'])


class DiabetPredictSchema(BaseModel):
    Pregnancies: int
    Glucose: int
    BloodPressure: int
    SkinThickness: int
    Insulin: float
    BMI: float
    DiabetesPedigreeFunction: float
    Age: int


@predict_router.post("/")
async def predict_diabetes(diabet: DiabetPredictSchema):

    df = pd.DataFrame([diabet.dict()])

    scaled_data = scaler.transform(df)

    prediction = model.predict(scaled_data)[0]
    probability = model.predict_proba(scaled_data)[0][1]

    result = "Diabetic" if prediction == 1 else "Not Diabetic"

    return {
        "prediction": result,
        "probability": float(probability)
    }