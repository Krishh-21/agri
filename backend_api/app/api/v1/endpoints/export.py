"""
Data Export/Import endpoints
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Dict, Any, List
from datetime import datetime
from app.db.database import get_db
from app.models.user import User
from app.models.farm import Farm, Field
from app.models.extended import (
    CropHistory, Expense, CropCalendar, IrrigationRecord,
    PestDisease, FieldNote
)
from app.api.v1.endpoints.auth import get_current_user

router = APIRouter()


@router.get("/export")
async def export_data(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Export all user data"""
    # Get user's farms
    farms = db.query(Farm).filter(Farm.user_id == current_user.id).all()
    farm_ids = [f.id for f in farms]
    
    # Get all related data
    fields = db.query(Field).filter(Field.farm_id.in_(farm_ids)).all()
    field_ids = [f.id for f in fields]
    
    crop_history = db.query(CropHistory).filter(CropHistory.user_id == current_user.id).all()
    expenses = db.query(Expense).filter(Expense.user_id == current_user.id).all()
    calendar_tasks = db.query(CropCalendar).filter(CropCalendar.user_id == current_user.id).all()
    irrigation = db.query(IrrigationRecord).filter(IrrigationRecord.user_id == current_user.id).all()
    pests = db.query(PestDisease).filter(PestDisease.user_id == current_user.id).all()
    notes = db.query(FieldNote).filter(FieldNote.user_id == current_user.id).all()
    
    export_data = {
        "export_date": datetime.utcnow().isoformat(),
        "user": {
            "id": current_user.id,
            "username": current_user.username,
            "email": current_user.email,
            "full_name": current_user.full_name
        },
        "farms": [{
            "id": f.id,
            "name": f.name,
            "location": f.location,
            "area_acres": f.area_acres,
            "soil_type": f.soil_type,
            "created_at": f.created_at.isoformat() if f.created_at else None
        } for f in farms],
        "fields": [{
            "id": f.id,
            "farm_id": f.farm_id,
            "name": f.name,
            "area_acres": f.area_acres,
            "soil_ph": f.soil_ph,
            "nitrogen": f.nitrogen,
            "phosphorus": f.phosphorus,
            "potassium": f.potassium,
            "temperature": f.temperature,
            "humidity": f.humidity,
            "rainfall": f.rainfall,
            "created_at": f.created_at.isoformat() if f.created_at else None
        } for f in fields],
        "crop_history": [{
            "id": h.id,
            "field_id": h.field_id,
            "crop_name": h.crop_name,
            "planting_date": h.planting_date.isoformat() if h.planting_date else None,
            "harvest_date": h.harvest_date.isoformat() if h.harvest_date else None,
            "predicted_yield": h.predicted_yield,
            "actual_yield": h.actual_yield,
            "predicted_income": h.predicted_income,
            "actual_income": h.actual_income,
            "season": h.season,
            "year": h.year,
            "notes": h.notes
        } for h in crop_history],
        "expenses": [{
            "id": e.id,
            "field_id": e.field_id,
            "category": e.category,
            "description": e.description,
            "amount": e.amount,
            "date": e.date.isoformat() if e.date else None,
            "payment_method": e.payment_method
        } for e in expenses],
        "calendar_tasks": [{
            "id": t.id,
            "field_id": t.field_id,
            "crop_name": t.crop_name,
            "activity_type": t.activity_type,
            "scheduled_date": t.scheduled_date.isoformat() if t.scheduled_date else None,
            "completed_date": t.completed_date.isoformat() if t.completed_date else None,
            "is_completed": t.is_completed,
            "notes": t.notes
        } for t in calendar_tasks],
        "irrigation": [{
            "id": i.id,
            "field_id": i.field_id,
            "irrigation_date": i.irrigation_date.isoformat() if i.irrigation_date else None,
            "water_amount_liters": i.water_amount_liters,
            "irrigation_method": i.irrigation_method,
            "cost": i.cost
        } for i in irrigation],
        "pest_disease": [{
            "id": p.id,
            "field_id": p.field_id,
            "crop_name": p.crop_name,
            "type": p.type,
            "name": p.name,
            "severity": p.severity,
            "detected_date": p.detected_date.isoformat() if p.detected_date else None,
            "status": p.status,
            "treatment": p.treatment
        } for p in pests],
        "field_notes": [{
            "id": n.id,
            "field_id": n.field_id,
            "title": n.title,
            "content": n.content,
            "note_date": n.note_date.isoformat() if n.note_date else None,
            "tags": n.tags
        } for n in notes]
    }
    
    return export_data


@router.post("/import")
async def import_data(
    data: Dict[str, Any],
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Import user data"""
    # This is a basic import - in production, add validation and error handling
    imported_count = {
        "farms": 0,
        "fields": 0,
        "crop_history": 0,
        "expenses": 0,
        "calendar_tasks": 0
    }
    
    # Import farms
    if "farms" in data:
        for farm_data in data["farms"]:
            farm = Farm(
                user_id=current_user.id,
                name=farm_data.get("name", "Imported Farm"),
                location=farm_data.get("location", "India"),
                area_acres=farm_data.get("area_acres", 0.0),
                soil_type=farm_data.get("soil_type")
            )
            db.add(farm)
            imported_count["farms"] += 1
    
    db.commit()
    
    return {
        "message": "Data imported successfully",
        "imported": imported_count
    }

