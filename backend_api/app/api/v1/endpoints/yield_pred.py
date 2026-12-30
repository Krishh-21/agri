"""
Yield prediction endpoints
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import Optional
from app.services.yield_predictor import yield_predictor

router = APIRouter()


class YieldPredictionRequest(BaseModel):
    crop_name: str = Field(..., description="Name of the crop")
    nitrogen: float = Field(..., ge=0, description="Nitrogen content in soil (kg/acre)")
    phosphorus: float = Field(..., ge=0, description="Phosphorus content in soil (kg/acre)")
    potassium: float = Field(..., ge=0, description="Potassium content in soil (kg/acre)")
    temperature: float = Field(..., description="Average temperature (°C)")
    humidity: float = Field(..., ge=0, le=100, description="Average humidity (%)")
    ph: float = Field(..., ge=0, le=14, description="Soil pH level")
    rainfall: float = Field(..., ge=0, description="Total rainfall (mm)")
    area: float = Field(1.0, ge=0, description="Field area in acres")
    organic_carbon: Optional[float] = Field(None, ge=0, description="Organic carbon content (%)")
    electrical_conductivity: Optional[float] = Field(None, ge=0, description="Electrical conductivity (dS/m)")
    irrigation_available: bool = Field(True, description="Whether irrigation is available")


@router.post("/predict")
async def predict_yield(request: YieldPredictionRequest):
    """
    Predict crop yield based on environmental conditions
    """
    try:
        result = yield_predictor.predict_yield(
            crop_name=request.crop_name,
            nitrogen=request.nitrogen,
            phosphorus=request.phosphorus,
            potassium=request.potassium,
            temperature=request.temperature,
            humidity=request.humidity,
            ph=request.ph,
            rainfall=request.rainfall,
            area=request.area,
            organic_carbon=request.organic_carbon,
            electrical_conductivity=request.electrical_conductivity,
            irrigation_available=request.irrigation_available
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error predicting yield: {str(e)}")


@router.get("/crops")
async def get_available_crops():
    """
    Get list of crops available for yield prediction
    """
    from app.services.indian_crops import get_crop_info
    
    # List of available crops
    crop_names = ["rice", "wheat", "maize", "cotton", "chickpea", "sugarcane", 
                  "potato", "tomato", "groundnut", "soybean", "mustard", "barley"]
    
    crops = []
    for crop_name in crop_names:
        crop_info = get_crop_info(crop_name)
        if crop_info:
            crops.append({
                "name": crop_name,
                "hindi_name": crop_info.get("hindi", ""),
                "base_yield_kg_acre": crop_info.get("base_yield", 0),
                "base_price_inr_kg": crop_info.get("base_price", 0),
                "seasons": crop_info.get("seasons", [])
            })
    
    return {"crops": crops}

