# This is the main App file

import warnings
from sklearn.exceptions import InconsistentVersionWarning

# hide scikit-learn version-mismatch warnings
warnings.filterwarnings("ignore", category=InconsistentVersionWarning)

from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import joblib

#  scikit-learn ≥1.7.0 incompatibility
import sklearn.compose._column_transformer as _ct

if not hasattr(_ct, "_RemainderColsList"):
    # create a simple subclass of list so instances have a __dict__
    class _RemainderColsList(list):
        pass

    _ct._RemainderColsList = _RemainderColsList

# Load pipeline (handles preprocessing + prediction)
model = joblib.load("best_model_RandomForest.pkl")

app = FastAPI(title="Titanic Survival Prediction API")

class Passenger(BaseModel):
    Pclass: int
    Sex: str
    Age: float
    SibSp: int
    Parch: int
    Fare: float
    Embarked: str
    Title: str

@app.get("/")
def root():
    return {"message": "Titanic Survival Prediction API is running!"}

@app.post("/predict")
def predict(passenger: Passenger):
    df = pd.DataFrame([passenger.dict()])
    pred = model.predict(df)[0]
    prob = model.predict_proba(df)[0][1] if hasattr(model, "predict_proba") else None
    return {
        "prediction": int(pred),
        "survival_probability": float(prob) if prob is not None else None
    }
