"""
Income optimization endpoints
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import List, Dict
from app.services.income_optimizer import income_optimizer

router = APIRouter()


class CropOption(BaseModel):
    crop_name: str
    expected_income: float = Field(..., ge=0)
    area: float = Field(..., ge=0)
    cost_per_acre: float = Field(..., ge=0)
    confidence_score: float = Field(..., ge=0, le=1)


class IncomeOptimizationRequest(BaseModel):
    available_area: float = Field(..., ge=0, description="Available area in acres")
    budget: float = Field(..., ge=0, description="Available budget in USD")
    crops: List[CropOption] = Field(..., min_items=1)


@router.post("/optimize")
async def optimize_income(request: IncomeOptimizationRequest):
    """
    Optimize income based on available area and budget
    """
    try:
        crops_data = [crop.dict() for crop in request.crops]
        result = income_optimizer.optimize_income(
            available_area=request.available_area,
            budget=request.budget,
            crops_data=crops_data
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error optimizing income: {str(e)}")


@router.post("/compare")
async def compare_crops(crops: List[CropOption]):
    """
    Compare multiple crop options
    """
    try:
        crops_data = [crop.dict() for crop in crops]
        result = income_optimizer.compare_crops(crops_data)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error comparing crops: {str(e)}")



