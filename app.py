
from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import joblib
from typing import Dict

app = FastAPI()

# Load our trained ML model
model = joblib.load("student_model.pkl")


from pydantic import BaseModel, Field

class Student(BaseModel):
    study_hours: float = Field(ge=0, le=24)
    attendance: float = Field(ge=0, le=100)

class PredictionResponse(BaseModel):
    prediction: str
    probabilities: Dict[str, float]

@app.get("/")
def home():
    return {"message": "Student Performance Predictor API"}


@app.post("/predict", response_model=PredictionResponse)
def predict_student(student: Student):

    new_student = pd.DataFrame({
        "Study_Hours": [student.study_hours],
        "Attendance": [student.attendance]
    })

    prediction = model.predict(new_student)
    probabilities = model.predict_proba(new_student)

    probability_results = {}

    for result, probability in zip(model.classes_, probabilities[0]):
        probability_results[result] = round(probability * 100, 2)

    return {
        "prediction": prediction[0],
        "probabilities": probability_results
    }
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": "Student Predictor API is working!"
    }