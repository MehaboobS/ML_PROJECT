from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
import joblib
import pandas as pd
import sys

from custom_transformers import RFESelectorTransformer

# Fix for pickle
sys.modules['__main__'].RFESelectorTransformer = RFESelectorTransformer

app = FastAPI()

model = joblib.load("final.pkl")

# Serve static files
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def home():
    return FileResponse("static/index.html")

# Input schema
class HeartInput(BaseModel):
    age: float
    trestbps: float
    chol: float
    thalch: float
    oldpeak: float
    sex_Male: int
    cp_atypical_angina: int
    cp_non_anginal: int
    cp_typical_angina: int
    fbs_True: int
    restecg_normal: int
    restecg_st_t_wave_abnormality: int
    exang_True: int
    slope_flat: int
    slope_upsloping: int
    ca_1_0: int
    ca_2_0: int
    ca_3_0: int
    thal_normal: int
    thal_reversable_defect: int


@app.post("/predict")
def predict(data: HeartInput):
    df = pd.DataFrame([data.dict()])

    # Rename columns (important)
    df = df.rename(columns={
        "cp_atypical_angina": "cp_atypical angina",
        "cp_non_anginal": "cp_non-anginal",
        "cp_typical_angina": "cp_typical angina",
        "restecg_st_t_wave_abnormality": "restecg_st-t abnormality",
        "ca_1_0": "ca_1.0",
        "ca_2_0": "ca_2.0",
        "ca_3_0": "ca_3.0",
        "thal_reversable_defect": "thal_reversable defect"
    })

    prediction = model.predict(df)[0]
    prob = model.predict_proba(df)[0]

    return {
        "prediction": int(prediction),
        "disease_prob": float(prob[1])
    }