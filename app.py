from fastapi import FastAPI
from pydantic import BaseModel
import numpy as np
import joblib

model = joblib.load("loan_model.pkl")

app = FastAPI(title="Loan Prediction API")



class LoanData(BaseModel):
    Gender: int
    Married: int
    Dependents: int
    Education: int
    Self_Employed: int
    ApplicantIncome: float
    CoapplicantIncome: float
    LoanAmount: float
    Loan_Amount_Term: float
    Credit_History: float
    Property_Area: int
    Total_Income: float
    Loan_Income_Ratio: float
    EMI: float


@app.get("/")
def home():
    return {"message": "Loan Prediction API is running 🚀"}


@app.post("/predict")
def predict(data: LoanData):

    input_data = np.array([[
        data.Gender,
        data.Married,
        data.Dependents,
        data.Education,
        data.Self_Employed,
        data.ApplicantIncome,
        data.CoapplicantIncome,
        data.LoanAmount,
        data.Loan_Amount_Term,
        data.Credit_History,
        data.Property_Area,
        data.Total_Income,
        data.Loan_Income_Ratio,
        data.EMI
    ]], dtype=float)

    prediction = model.predict(input_data)[0]

    return {
        "prediction": int(prediction),
        "result": "Approved ✅" if prediction == 1 else "Rejected ❌"
    }