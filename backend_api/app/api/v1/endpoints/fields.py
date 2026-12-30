"""
Field management endpoints
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List, Optional
from app.db.database import get_db
from app.models.farm import Field, Farm
from app.models.user import User
from app.api.v1.endpoints.auth import get_current_user
from app.services.ml_service import crop_service

router = APIRouter()


class FieldCreate(BaseModel):
    name: str
    area_acres: float
    soil_ph: Optional[float] = None
    nitrogen: Optional[float] = None
    phosphorus: Optional[float] = None
    potassium: Optional[float] = None
    temperature: Optional[float] = None
    humidity: Optional[float] = None
    rainfall: Optional[float] = None


class FieldResponse(BaseModel):
    id: int
    farm_id: int
    name: str
    area_acres: float
    soil_ph: Optional[float]
    nitrogen: Optional[float]
    phosphorus: Optional[float]
    potassium: Optional[float]
    temperature: Optional[float]
    humidity: Optional[float]
    rainfall: Optional[float]
    
    class Config:
        from_attributes = True


def get_or_create_user_farm(user_id: int, db: Session) -> Farm:
    """Get or create a default farm for the user"""
    farm = db.query(Farm).filter(Farm.user_id == user_id).first()
    if not farm:
        # Create a default farm for the user
        farm = Farm(
            user_id=user_id,
            name="My Farm",
            location="India",
            area_acres=0.0
        )
        db.add(farm)
        db.commit()
        db.refresh(farm)
    return farm


@router.post("/", response_model=FieldResponse)
async def create_field(
    field: FieldCreate, 
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Create a new field for the current user"""
    # Get or create farm for the user
    farm = get_or_create_user_farm(current_user.id, db)
    
    # Create field with user's farm
    db_field = Field(
        farm_id=farm.id,
        **field.dict()
    )
    db.add(db_field)
    db.commit()
    db.refresh(db_field)
    return db_field


@router.get("/", response_model=List[FieldResponse])
async def get_fields(
    skip: int = 0, 
    limit: int = 100, 
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get all fields for the current user"""
    # Get user's farm
    farm = db.query(Farm).filter(Farm.user_id == current_user.id).first()
    if not farm:
        return []
    
    # Get fields for user's farm
    fields = db.query(Field).filter(Field.farm_id == farm.id).offset(skip).limit(limit).all()
    return fields


@router.get("/{field_id}", response_model=FieldResponse)
async def get_field(
    field_id: int, 
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get a specific field (only if it belongs to the current user)"""
    # Get user's farm
    farm = db.query(Farm).filter(Farm.user_id == current_user.id).first()
    if not farm:
        raise HTTPException(status_code=404, detail="Field not found")
    
    # Get field and verify it belongs to user's farm
    field = db.query(Field).filter(
        Field.id == field_id,
        Field.farm_id == farm.id
    ).first()
    if not field:
        raise HTTPException(status_code=404, detail="Field not found")
    return field


@router.post("/{field_id}/recommend")
async def get_field_recommendation(
    field_id: int, 
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get crop recommendation for a specific field (only if it belongs to the current user)"""
    # Get user's farm
    farm = db.query(Farm).filter(Farm.user_id == current_user.id).first()
    if not farm:
        raise HTTPException(status_code=404, detail="Field not found")
    
    # Get field and verify it belongs to user's farm
    field = db.query(Field).filter(
        Field.id == field_id,
        Field.farm_id == farm.id
    ).first()
    if not field:
        raise HTTPException(status_code=404, detail="Field not found")
    
    if not all([field.nitrogen, field.phosphorus, field.potassium, 
                field.temperature, field.humidity, field.soil_ph, field.rainfall]):
        raise HTTPException(
            status_code=400, 
            detail="Field data incomplete. Please provide all required parameters."
        )
    
    recommendation = crop_service.predict_crop(
        nitrogen=field.nitrogen,
        phosphorus=field.phosphorus,
        potassium=field.potassium,
        temperature=field.temperature,
        humidity=field.humidity,
        ph=field.soil_ph,
        rainfall=field.rainfall
    )
    
    return recommendation


