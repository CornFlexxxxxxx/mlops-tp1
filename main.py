from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

# Initialize FastAPI app
app = FastAPI(title="House Price Prediction API")

# Load the model
model = joblib.load('regression.joblib')

# Define the input data structure (matching actual model features)
class HouseFeatures(BaseModel):
    size: float
    nb_rooms: int
    garden: int  # 0 or 1

# Define the output data structure
class PredictionResponse(BaseModel):
    y_pred: float

# Root endpoint
@app.get("/")
def read_root():
    return {"message": "House Price Prediction API is running!"}

# GET endpoint (preamble step 1)
@app.get("/predict")
def predict_get():
    return {"y_pred": 2}

# POST endpoint with actual model prediction (preamble step 3 & 4)
@app.post("/predict", response_model=PredictionResponse)
def predict_post(house: HouseFeatures):
    # Prepare input for the model (order: size, nb_rooms, garden)
    input_data = np.array([[house.size, house.nb_rooms, house.garden]])
    
    # Make prediction
    prediction = model.predict(input_data)[0]
    
    return {"y_pred": float(prediction)}