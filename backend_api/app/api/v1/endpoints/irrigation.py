"""
Irrigation Management endpoints
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime, timedelta
from app.db.database import get_db
from app.models.user import User
from app.models.farm import Farm, Field
from app.models.extended import IrrigationRecord
from app.api.v1.endpoints.auth import get_current_user

router = APIRouter()


class IrrigationRecordCreate(BaseModel):
    field_id: int
    irrigation_date: datetime
    water_amount_liters: Optional[float] = None
    irrigation_method: Optional[str] = None
    duration_minutes: Optional[int] = None
    cost: Optional[float] = None
    notes: Optional[str] = None


class IrrigationRecordResponse(BaseModel):
    id: int
    field_id: int
    irrigation_date: datetime
    water_amount_liters: Optional[float]
    irrigation_method: Optional[str]
    duration_minutes: Optional[int]
    cost: Optional[float]
    notes: Optional[str]
    created_at: datetime
    
    class Config:
        from_attributes = True


@router.post("/", response_model=IrrigationRecordResponse)
async def create_irrigation_record(
    record: IrrigationRecordCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Create a new irrigation record"""
    # Verify field belongs to user
    farm = db.query(Farm).filter(Farm.user_id == current_user.id).first()
    if not farm:
        raise HTTPException(status_code=404, detail="Farm not found")
    
    field = db.query(Field).filter(
        Field.id == record.field_id,
        Field.farm_id == farm.id
    ).first()
    if not field:
        raise HTTPException(status_code=404, detail="Field not found")
    
    db_record = IrrigationRecord(
        user_id=current_user.id,
        **record.dict()
    )
    db.add(db_record)
    db.commit()
    db.refresh(db_record)
    return db_record


@router.get("/", response_model=List[IrrigationRecordResponse])
async def get_irrigation_records(
    field_id: Optional[int] = None,
    start_date: Optional[datetime] = None,
    end_date: Optional[datetime] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get irrigation records"""
    query = db.query(IrrigationRecord).filter(IrrigationRecord.user_id == current_user.id)
    
    if field_id:
        farm = db.query(Farm).filter(Farm.user_id == current_user.id).first()
        if farm:
            field = db.query(Field).filter(
                Field.id == field_id,
                Field.farm_id == farm.id
            ).first()
            if field:
                query = query.filter(IrrigationRecord.field_id == field_id)
    
    if start_date:
        query = query.filter(IrrigationRecord.irrigation_date >= start_date)
    
    if end_date:
        query = query.filter(IrrigationRecord.irrigation_date <= end_date)
    
    records = query.order_by(IrrigationRecord.irrigation_date.desc()).all()
    return records


@router.get("/calculate/{field_id}")
async def calculate_irrigation_needs(
    field_id: int,
    crop_name: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Calculate irrigation needs for a field and crop"""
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
    
    # Water requirements per crop (liters per acre per day) - example values
    crop_water_needs = {
        "Rice": 8000,
        "Wheat": 4000,
        "Cotton": 6000,
        "Sugarcane": 10000,
    }
    
    daily_need = crop_water_needs.get(crop_name, 5000)
    weekly_need = daily_need * 7
    monthly_need = daily_need * 30
    
    # Check recent rainfall
    recent_rainfall = field.rainfall or 0
    rainfall_contribution = recent_rainfall * 10  # Approx 10L per mm per acre
    
    # Calculate actual need
    actual_weekly_need = max(0, weekly_need - rainfall_contribution)
    
    return {
        "field_id": field_id,
        "crop_name": crop_name,
        "daily_requirement_liters": daily_need,
        "weekly_requirement_liters": weekly_need,
        "monthly_requirement_liters": monthly_need,
        "rainfall_contribution": rainfall_contribution,
        "actual_weekly_need": actual_weekly_need,
        "recommended_frequency": "Every 3-4 days" if actual_weekly_need > 0 else "No irrigation needed",
        "area_acres": field.area_acres
    }


@router.get("/stats/{field_id}")
async def get_irrigation_stats(
    field_id: int,
    months: int = 3,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get irrigation statistics for a field"""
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
    
    start_date = datetime.utcnow() - timedelta(days=months * 30)
    
    records = db.query(IrrigationRecord).filter(
        IrrigationRecord.field_id == field_id,
        IrrigationRecord.irrigation_date >= start_date
    ).all()
    
    total_water = sum(r.water_amount_liters or 0 for r in records)
    total_cost = sum(r.cost or 0 for r in records)
    total_irrigations = len(records)
    
    return {
        "field_id": field_id,
        "period_months": months,
        "total_irrigations": total_irrigations,
        "total_water_liters": total_water,
        "total_cost": total_cost,
        "average_per_irrigation": total_water / total_irrigations if total_irrigations > 0 else 0
    }

