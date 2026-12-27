from contextlib import asynccontextmanager

import joblib
import pandas as pd
from fastapi import FastAPI, Request

from api.schemas import HouseFeatures, PredictionResponse
from src.data_preprocessing import MODEL_PATH


@asynccontextmanager
async def lifespan(app: FastAPI):
    if not MODEL_PATH.is_file():
        raise RuntimeError(f"Model not found at {MODEL_PATH}. Run python -m src.train first.")
    app.state.model = joblib.load(MODEL_PATH)
    yield


app = FastAPI(title="House Price Prediction API", lifespan=lifespan)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict", response_model=PredictionResponse)
def predict(house: HouseFeatures, request: Request):
    features = pd.DataFrame([house.model_dump()])
    price = request.app.state.model.predict(features)[0]
    return PredictionResponse(predicted_price=float(price))