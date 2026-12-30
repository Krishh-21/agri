"""
Pest and Disease Management endpoints
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from app.db.database import get_db
from app.models.user import User
from app.models.farm import Farm, Field
from app.models.extended import PestDisease
from app.api.v1.endpoints.auth import get_current_user

router = APIRouter()


class PestDiseaseCreate(BaseModel):
    field_id: int
    crop_name: str
    type: str  # pest or disease
    name: str
    description: Optional[str] = None
    severity: str  # low, medium, high
    detected_date: datetime
    treatment: Optional[str] = None
    image_url: Optional[str] = None


class PestDiseaseResponse(BaseModel):
    id: int
    field_id: int
    crop_name: str
    type: str
    name: str
    description: Optional[str]
    severity: str
    detected_date: datetime
    treatment: Optional[str]
    status: str
    image_url: Optional[str]
    created_at: datetime
    
    class Config:
        from_attributes = True


@router.post("/", response_model=PestDiseaseResponse)
async def create_pest_disease(
    pest_disease: PestDiseaseCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Report a new pest or disease"""
    # Verify field belongs to user
    farm = db.query(Farm).filter(Farm.user_id == current_user.id).first()
    if not farm:
        raise HTTPException(status_code=404, detail="Farm not found")
    
    field = db.query(Field).filter(
        Field.id == pest_disease.field_id,
        Field.farm_id == farm.id
    ).first()
    if not field:
        raise HTTPException(status_code=404, detail="Field not found")
    
    db_pest = PestDisease(
        user_id=current_user.id,
        **pest_disease.dict()
    )
    db.add(db_pest)
    db.commit()
    db.refresh(db_pest)
    return db_pest


@router.get("/", response_model=List[PestDiseaseResponse])
async def get_pest_disease(
    field_id: Optional[int] = None,
    type: Optional[str] = None,
    status: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get pest/disease records"""
    query = db.query(PestDisease).filter(PestDisease.user_id == current_user.id)
    
    if field_id:
        farm = db.query(Farm).filter(Farm.user_id == current_user.id).first()
        if farm:
            field = db.query(Field).filter(
                Field.id == field_id,
                Field.farm_id == farm.id
            ).first()
            if field:
                query = query.filter(PestDisease.field_id == field_id)
    
    if type:
        query = query.filter(PestDisease.type == type)
    
    if status:
        query = query.filter(PestDisease.status == status)
    
    records = query.order_by(PestDisease.detected_date.desc()).all()
    return records


@router.put("/{record_id}/resolve")
async def resolve_pest_disease(
    record_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Mark a pest/disease as resolved"""
    record = db.query(PestDisease).filter(
        PestDisease.id == record_id,
        PestDisease.user_id == current_user.id
    ).first()
    
    if not record:
        raise HTTPException(status_code=404, detail="Record not found")
    
    record.status = "resolved"
    db.commit()
    return {"message": "Record marked as resolved"}


@router.get("/database", response_model=List[dict])
async def get_pest_disease_database(
    crop_name: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Get pest/disease database information"""
    # This would typically come from a knowledge base
    # For now, return common pests/diseases
    database = [
        {
            "name": "Aphids",
            "type": "pest",
            "crops": ["Wheat", "Rice", "Cotton"],
            "description": "Small sap-sucking insects",
            "treatment": "Use neem oil or insecticidal soap"
        },
        {
            "name": "Leaf Blight",
            "type": "disease",
            "crops": ["Rice", "Wheat"],
            "description": "Fungal disease causing leaf spots",
            "treatment": "Apply fungicide and improve air circulation"
        },
        {
            "name": "Bollworm",
            "type": "pest",
            "crops": ["Cotton"],
            "description": "Larvae that feed on cotton bolls",
            "treatment": "Use Bt cotton or apply appropriate insecticides"
        }
    ]
    
    if crop_name:
        database = [d for d in database if crop_name in d.get("crops", [])]
    
    return database

