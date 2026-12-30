"""
Crop recommendation endpoints
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import Optional
from app.services.ml_service import crop_service

router = APIRouter()


class CropPredictionRequest(BaseModel):
    nitrogen: float = Field(..., ge=0, le=150, description="Nitrogen content in soil")
    phosphorus: float = Field(..., ge=0, le=150, description="Phosphorus content in soil")
    potassium: float = Field(..., ge=0, le=200, description="Potassium content in soil")
    temperature: float = Field(..., ge=-10, le=50, description="Temperature in Celsius")
    humidity: float = Field(..., ge=0, le=100, description="Humidity percentage")
    ph: float = Field(..., ge=0, le=14, description="Soil pH level")
    rainfall: float = Field(..., ge=0, le=500, description="Rainfall in mm")


class CropPredictionResponse(BaseModel):
    crop_name: str
    confidence_score: float
    expected_yield: float
    expected_income: float
    recommended_season: str
    fertilizer_suggestion: dict


@router.post("/recommend", response_model=CropPredictionResponse)
async def recommend_crop(request: CropPredictionRequest):
    """
    Get crop recommendation based on soil and weather conditions
    """
    try:
        result = crop_service.predict_crop(
            nitrogen=request.nitrogen,
            phosphorus=request.phosphorus,
            potassium=request.potassium,
            temperature=request.temperature,
            humidity=request.humidity,
            ph=request.ph,
            rainfall=request.rainfall
        )
        return CropPredictionResponse(**result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating recommendation: {str(e)}")


@router.get("/list")
async def list_crops():
    """
    Get list of available crops
    """
    return {
        "crops": crop_service.crop_labels,
        "total": len(crop_service.crop_labels)
    }



