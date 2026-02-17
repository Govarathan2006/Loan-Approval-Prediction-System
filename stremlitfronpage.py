import streamlit as st
import requests

st.title("Loan Prediction App 🚀")

# Input fields
Gender = st.selectbox("Gender (0=Female,1=Male)", [0,1])
Married = st.selectbox("Married (0=No,1=Yes)", [0,1])
Dependents = st.number_input("Dependents", 0, 5)
Education = st.selectbox("Education (0=Not Graduate,1=Graduate)", [0,1])
Self_Employed = st.selectbox("Self Employed (0=No,1=Yes)", [0,1])
ApplicantIncome = st.number_input("Applicant Income", 0)
CoapplicantIncome = st.number_input("Coapplicant Income", 0)
LoanAmount = st.number_input("Loan Amount", 0)
Loan_Amount_Term = st.number_input("Loan Term (months)", 0)
Credit_History = st.selectbox("Credit History (0=No,1=Yes)", [0,1])
Property_Area = st.selectbox("Property Area (0=Semi,1=Urban,2=Rural)", [0,1,2])
Total_Income = ApplicantIncome + CoapplicantIncome
Loan_Income_Ratio = LoanAmount / Total_Income if Total_Income != 0 else 0
EMI = LoanAmount / Loan_Amount_Term if Loan_Amount_Term != 0 else 0

# Button to predict
if st.button("Predict"):
    # Prepare data
    payload = {
        "Gender": Gender,
        "Married": Married,
        "Dependents": Dependents,
        "Education": Education,
        "Self_Employed": Self_Employed,
        "ApplicantIncome": ApplicantIncome,
        "CoapplicantIncome": CoapplicantIncome,
        "LoanAmount": LoanAmount,
        "Loan_Amount_Term": Loan_Amount_Term,
        "Credit_History": Credit_History,
        "Property_Area": Property_Area,
        "Total_Income": Total_Income,
        "Loan_Income_Ratio": Loan_Income_Ratio,
        "EMI": EMI
    }

    # Send POST request to FastAPI
    response = requests.post("http://127.0.0.1:8000/predict", json=payload)
    result = response.json()
    
    st.subheader("Prediction Result:")
    st.write(result)