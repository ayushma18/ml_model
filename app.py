from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import Annotated
from fastapi.responses import JSONResponse
from typing import Literal
import pickle 
import pandas as pd


#import the ml model
with open('model.pkl', 'rb') as f:
    model = pickle.load(f)
app = FastAPI()
#pydantic model to validate incoming data
class UserInput(BaseModel):
    age: Annotated[int, Field(gt=0, description="Age must be a positive integer")]
    weight: Annotated[float, Field(gt=0, description="Weight must be a positive number")]
    height: Annotated[float, Field(gt=0, description="Height must be a positive number")]
    smoker: Annotated[Literal['yes', 'no'], Field(description="Smoker status must be either 'yes' or 'no'")]
    charges: Annotated[float, Field(gt=0, description="Charges must be a positive number")]

    @property
    def bmi(self) -> float:
        # Height is assumed to be in meters
        return self.weight / (self.height ** 2)

    @property
    def lifestyle_risk(self) -> str:
        if self.smoker == 'yes' and self.bmi > 30:
            return "high"
        elif self.smoker == 'yes' or self.bmi > 27:
            return "medium"
        else:
            return "low"

    @property
    def age_group(self) -> str:
        if self.age < 18:
            return "child"
        elif 18 <= self.age < 45:
            return "adult"
        elif 45 <= self.age < 65:
            return "middle-aged"
        else:
            return "senior"
@app.post('/predict')
def predict_premium(data: UserInput):
    # Map age_group and lifestyle_risk to numeric values for model input
    age_group_map = {"child": 0, "adult": 1, "middle-aged": 2, "senior": 3}
    lifestyle_risk_map = {"low": 0, "medium": 1, "high": 2}
    input_df = pd.DataFrame([{
        'bmi': data.bmi,
        'age_group': age_group_map.get(data.age_group, 1),
        'lifestyle_risk': lifestyle_risk_map.get(data.lifestyle_risk, 0),
        'charges': data.charges
    }])
    prediction = model.predict(input_df)[0]
    # Calculate premium category based on predicted value
    if prediction < 1500:
        category = "Low"
    elif prediction < 2500:
        category = "Medium"
    else:
        category = "High"
    return JSONResponse(content={
        "predicted_premium": round(prediction, 2),
        "predicted_category": category
    })

           
    
     
                              
