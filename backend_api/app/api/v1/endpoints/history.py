"""
Crop History and Historical Data endpoints
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from app.db.database import get_db
from app.models.user import User
from app.models.farm import Farm, Field
from app.models.extended import CropHistory
from app.api.v1.endpoints.auth import get_current_user

router = APIRouter()


class CropHistoryCreate(BaseModel):
    field_id: int
    crop_name: str
    planting_date: Optional[datetime] = None
    harvest_date: Optional[datetime] = None
    predicted_yield: Optional[float] = None
    actual_yield: Optional[float] = None
    predicted_income: Optional[float] = None
    actual_income: Optional[float] = None
    notes: Optional[str] = None
    season: Optional[str] = None
    year: Optional[int] = None


class CropHistoryResponse(BaseModel):
    id: int
    field_id: int
    crop_name: str
    planting_date: Optional[datetime]
    harvest_date: Optional[datetime]
    predicted_yield: Optional[float]
    actual_yield: Optional[float]
    predicted_income: Optional[float]
    actual_income: Optional[float]
    notes: Optional[str]
    season: Optional[str]
    year: Optional[int]
    created_at: datetime
    
    class Config:
        from_attributes = True


@router.post("/", response_model=CropHistoryResponse)
async def create_crop_history(
    history: CropHistoryCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Create a new crop history record"""
    # Verify field belongs to user
    farm = db.query(Farm).filter(Farm.user_id == current_user.id).first()
    if not farm:
        raise HTTPException(status_code=404, detail="Farm not found")
    
    field = db.query(Field).filter(
        Field.id == history.field_id,
        Field.farm_id == farm.id
    ).first()
    if not field:
        raise HTTPException(status_code=404, detail="Field not found")
    
    db_history = CropHistory(
        user_id=current_user.id,
        **history.dict()
    )
    db.add(db_history)
    db.commit()
    db.refresh(db_history)
    return db_history


@router.get("/", response_model=List[CropHistoryResponse])
async def get_crop_history(
    field_id: Optional[int] = None,
    year: Optional[int] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get crop history for the current user"""
    query = db.query(CropHistory).filter(CropHistory.user_id == current_user.id)
    
    if field_id:
        # Verify field belongs to user
        farm = db.query(Farm).filter(Farm.user_id == current_user.id).first()
        if farm:
            field = db.query(Field).filter(
                Field.id == field_id,
                Field.farm_id == farm.id
            ).first()
            if field:
                query = query.filter(CropHistory.field_id == field_id)
            else:
                return []
        else:
            return []
    
    if year:
        query = query.filter(CropHistory.year == year)
    
    history = query.order_by(CropHistory.created_at.desc()).all()
    return history


@router.get("/{history_id}", response_model=CropHistoryResponse)
async def get_crop_history_item(
    history_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get a specific crop history record"""
    history = db.query(CropHistory).filter(
        CropHistory.id == history_id,
        CropHistory.user_id == current_user.id
    ).first()
    
    if not history:
        raise HTTPException(status_code=404, detail="History record not found")
    
    return history


@router.put("/{history_id}", response_model=CropHistoryResponse)
async def update_crop_history(
    history_id: int,
    history: CropHistoryCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Update a crop history record"""
    db_history = db.query(CropHistory).filter(
        CropHistory.id == history_id,
        CropHistory.user_id == current_user.id
    ).first()
    
    if not db_history:
        raise HTTPException(status_code=404, detail="History record not found")
    
    # Update fields
    for key, value in history.dict().items():
        setattr(db_history, key, value)
    
    db.commit()
    db.refresh(db_history)
    return db_history


@router.delete("/{history_id}")
async def delete_crop_history(
    history_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Delete a crop history record"""
    history = db.query(CropHistory).filter(
        CropHistory.id == history_id,
        CropHistory.user_id == current_user.id
    ).first()
    
    if not history:
        raise HTTPException(status_code=404, detail="History record not found")
    
    db.delete(history)
    db.commit()
    return {"message": "History record deleted successfully"}


@router.get("/stats/summary", response_model=dict)
async def get_history_summary(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get summary statistics from crop history"""
    from sqlalchemy import func
    
    total_records = db.query(CropHistory).filter(
        CropHistory.user_id == current_user.id
    ).count()
    
    total_income = db.query(func.sum(CropHistory.actual_income)).filter(
        CropHistory.user_id == current_user.id
    ).scalar() or 0.0
    
    total_yield = db.query(func.sum(CropHistory.actual_yield)).filter(
        CropHistory.user_id == current_user.id
    ).scalar() or 0.0
    
    # Top crops by income
    top_crops = db.query(
        CropHistory.crop_name,
        func.sum(CropHistory.actual_income).label('total_income')
    ).filter(
        CropHistory.user_id == current_user.id
    ).group_by(CropHistory.crop_name).order_by(
        func.sum(CropHistory.actual_income).desc()
    ).limit(5).all()
    
    return {
        "total_records": total_records,
        "total_income": float(total_income),
        "total_yield": float(total_yield),
        "top_crops": [{"crop": c.crop_name, "income": float(c.total_income)} for c in top_crops]
    }

