# predict_api.py

from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd
from config import collection  # MongoDB collection

# Initialize FastAPI app
app = FastAPI(title="House Price Predictor API")

# Load the trained model
model = joblib.load("model.pkl")

# Define input schema using Pydantic
class CustomerInput(BaseModel):
    area: int
    bedrooms: int

# Health check route
@app.get("/")
def root():
    return {"message": " FastAPI House Price Prediction is running!"}

# Prediction route
@app.post("/predict/")
def predict_monthly_price(data: CustomerInput):
    try:
        input_dict = data.dict()
        df = pd.DataFrame([input_dict])

        # Model prediction
        prediction = model.predict(df)[0]
        predicted_price = round(float(prediction), 2)

        # Save prediction result to MongoDB
        record = {
            "area": input_dict["area"],
            "bedrooms": input_dict["bedrooms"],
            "predicted_monthly_price": predicted_price
        }
        collection.insert_one(record)

        return {"predicted_monthly_price": predicted_price}

    except Exception as e:
        return {"error": f"Prediction failed: {str(e)}"}
