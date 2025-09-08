from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

app = FastAPI()

model = joblib.load("regression.joblib")

class HouseFeatures(BaseModel):
    size: float
    nb_rooms: int
    garden: int

@app.post("/predict")
def predict_post(house: HouseFeatures):
    input_data = np.array([[house.size, house.nb_rooms, house.garden]])
    
    prediction = model.predict(input_data)
    
    return {"y_pred": float(prediction[0])}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)