from fastapi import FastAPI
from app.schemas.rice import PredictionInput
import pandas as pd
from app.services.predict import make_prediction
from app.services.weather import get_Weather

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Rice Yield API is running"}

@app.get("/test")
def test():
    return {"status":"Hello Backend"}

@app.post("/weather")
def getWeather(data:dict):
    return get_Weather(data)
    
@app.post("/predict")
def predict_yield(data: PredictionInput):
    result = make_prediction(data)
    return result
    