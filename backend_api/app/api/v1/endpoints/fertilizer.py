"""
Fertilizer Calculator endpoints
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime
from app.db.database import get_db
from app.models.user import User
from app.models.farm import Farm, Field
from app.models.extended import FertilizerRecommendation
from app.api.v1.endpoints.auth import get_current_user

router = APIRouter()


class FertilizerRequest(BaseModel):
    field_id: int
    crop_name: str
    target_yield: Optional[float] = None


class FertilizerResponse(BaseModel):
    id: int
    field_id: int
    crop_name: str
    nitrogen_required: Optional[float]
    phosphorus_required: Optional[float]
    potassium_required: Optional[float]
    organic_alternatives: Optional[str]
    application_schedule: Optional[Dict[str, Any]]
    estimated_cost: Optional[float]
    created_at: datetime
    
    class Config:
        from_attributes = True


@router.post("/calculate", response_model=FertilizerResponse)
async def calculate_fertilizer(
    request: FertilizerRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Calculate fertilizer requirements for a field and crop"""
    # Verify field belongs to user
    farm = db.query(Farm).filter(Farm.user_id == current_user.id).first()
    if not farm:
        raise HTTPException(status_code=404, detail="Farm not found")
    
    field = db.query(Field).filter(
        Field.id == request.field_id,
        Field.farm_id == farm.id
    ).first()
    if not field:
        raise HTTPException(status_code=404, detail="Field not found")
    
    # Calculate based on soil test and crop requirements
    # This is a simplified calculation - in production, use proper formulas
    
    # Base requirements per crop (kg/acre) - example values
    crop_requirements = {
        "Rice": {"N": 120, "P": 60, "K": 60},
        "Wheat": {"N": 100, "P": 50, "K": 50},
        "Cotton": {"N": 80, "P": 40, "K": 40},
        "Sugarcane": {"N": 150, "P": 75, "K": 75},
    }
    
    requirements = crop_requirements.get(request.crop_name, {"N": 100, "P": 50, "K": 50})
    
    # Adjust based on existing soil nutrients
    nitrogen_required = max(0, requirements["N"] - (field.nitrogen or 0) * 2)
    phosphorus_required = max(0, requirements["P"] - (field.phosphorus or 0) * 2)
    potassium_required = max(0, requirements["K"] - (field.potassium or 0) * 2)
    
    # Organic alternatives
    organic_alternatives = f"For {request.crop_name}: Use compost, vermicompost, or farmyard manure. " \
                          f"Approx {nitrogen_required * 0.1:.1f} tons of compost per acre."
    
    # Application schedule
    application_schedule = {
        "basal": {
            "timing": "At planting",
            "nitrogen": nitrogen_required * 0.3,
            "phosphorus": phosphorus_required,
            "potassium": potassium_required
        },
        "top_dressing_1": {
            "timing": "30 days after planting",
            "nitrogen": nitrogen_required * 0.4
        },
        "top_dressing_2": {
            "timing": "60 days after planting",
            "nitrogen": nitrogen_required * 0.3
        }
    }
    
    # Estimated cost (₹ per kg: N=50, P=60, K=55)
    estimated_cost = (nitrogen_required * 50 + phosphorus_required * 60 + potassium_required * 55) * field.area_acres
    
    # Save recommendation
    recommendation = FertilizerRecommendation(
        field_id=request.field_id,
        crop_name=request.crop_name,
        nitrogen_required=nitrogen_required,
        phosphorus_required=phosphorus_required,
        potassium_required=potassium_required,
        organic_alternatives=organic_alternatives,
        application_schedule=application_schedule,
        estimated_cost=estimated_cost
    )
    db.add(recommendation)
    db.commit()
    db.refresh(recommendation)
    
    return recommendation


@router.get("/recommendations/{field_id}", response_model=List[FertilizerResponse])
async def get_fertilizer_recommendations(
    field_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get fertilizer recommendations for a field"""
    # Verify field belongs to user
    farm = db.query(Farm).filter(Farm.user_id == current_user.id).first()
    if not farm:
        raise HTTPException(status_code=404, detail="Farm not found")
    
    field = db.query(Field).filter(
        Field.id == field_id,
        Field.farm_id == farm.id
    ).first()
    if not field:
        raise HTTPException(status_code=404, detail="Field not found")
    
    recommendations = db.query(FertilizerRecommendation).filter(
        FertilizerRecommendation.field_id == field_id
    ).order_by(FertilizerRecommendation.created_at.desc()).all()
    
    return recommendations

