# Loan-Approval-Prediction-System
This project predicts whether a loan application will be approved or not using Machine Learning. The model is trained on a Kaggle dataset and deployed using FastAPI. A Streamlit web application is built to interact with the API and display real-time predictions.

Machine Learning Workflow
  Data Cleaning & Preprocessing
  Missing Value Handling
  Feature Engineering
  Train-Test Split
  Hyperparameter Tuning using GridSearchCV
  RandomForestClassifier Model
  81% Model Accuracy
  REST API built with FastAPI
  Interactive Frontend using Streamlit
Tech Stack

Python
  Pandas
  NumPy
  Scikit-learn
  FastAPI
  Streamlit
  Uvicorn
Model Details

Algorithm Used: Random Forest Classifier
Accuracy Achieved: 81%

Evaluation Metrics:  

Accuracy: 0.8162162162162162

precision    recall  f1-score   support

         0.0       0.92      0.52      0.67        65
         1.0       0.79      0.97      0.87       120

    accuracy                           0.82       185
   macro avg       0.85      0.75      0.77       185
weighted avg       0.84      0.82      0.80       185
