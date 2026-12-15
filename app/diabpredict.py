
from fastapi import FastAPI
import pandas as pd

from app.model_loader import model, scaler
from app.schemas import PatientData

app = FastAPI(
    title="GlucoSense",
    description="AI-Based Diabetes Classification Service",
    version="1.0.0",
    docs_url=None,
    redoc_url=None,
    openapi_url=None
)


# Welcome endpoint
@app.get("/")
def home():
    return {
        "project": "GlucoSense",
        "message": "Welcome to GlucoSense - Smarter Insights, Better Health!",
        "service": "Diabetes Classification API",
        "status": "Active"
    }


# Health monitoring endpoint
@app.get("/health")
def health_check():
    return {
        "service": "GlucoSense",
        "health": "Operational",
        "model_loaded": model is not None
    }


# Model information endpoint
@app.get("/model")
def model_details():
    return {
        "project": "GlucoSense",
        "algorithm": type(model).__name__,
        "purpose": "Diabetes Classification",
        "status": "Ready" if model is not None else "Unavailable"
    }


# Patient prediction endpoint
@app.post("/predict")
def predict(patient: PatientData):

    # Prepare patient input
    patient_data = pd.DataFrame([patient.model_dump()])

    # Transform input using saved scaler
    processed_data = scaler.transform(patient_data)

    # Generate prediction
    result = model.predict(processed_data)[0]

    # Return classification result
    return {
        "project": "GlucoSense",
        "algorithm": type(model).__name__,
        "result": {
            "prediction": int(result),
            "classification": (
                "Diabetes Detected"
                if result == 1
                else "No Diabetes Detected"
            )
        },
        "note": "This result is an AI-generated classification, not a medical diagnosis."
    }
