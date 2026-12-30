"""
Crop Calendar and Task Management endpoints
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime, timedelta
from app.db.database import get_db
from app.models.user import User
from app.models.farm import Farm, Field
from app.models.extended import CropCalendar
from app.api.v1.endpoints.auth import get_current_user

router = APIRouter()


class CalendarTaskCreate(BaseModel):
    field_id: int
    crop_name: str
    activity_type: str
    scheduled_date: datetime
    notes: Optional[str] = None
    reminder_days: int = 7


class CalendarTaskResponse(BaseModel):
    id: int
    field_id: int
    crop_name: str
    activity_type: str
    scheduled_date: datetime
    completed_date: Optional[datetime]
    is_completed: bool
    notes: Optional[str]
    reminder_days: int
    created_at: datetime
    
    class Config:
        from_attributes = True


@router.post("/", response_model=CalendarTaskResponse)
async def create_calendar_task(
    task: CalendarTaskCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Create a new calendar task"""
    # Verify field belongs to user
    farm = db.query(Farm).filter(Farm.user_id == current_user.id).first()
    if not farm:
        raise HTTPException(status_code=404, detail="Farm not found")
    
    field = db.query(Field).filter(
        Field.id == task.field_id,
        Field.farm_id == farm.id
    ).first()
    if not field:
        raise HTTPException(status_code=404, detail="Field not found")
    
    db_task = CropCalendar(
        user_id=current_user.id,
        **task.dict()
    )
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task


@router.get("/", response_model=List[CalendarTaskResponse])
async def get_calendar_tasks(
    field_id: Optional[int] = None,
    activity_type: Optional[str] = None,
    upcoming_only: bool = False,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get calendar tasks for the current user"""
    query = db.query(CropCalendar).filter(CropCalendar.user_id == current_user.id)
    
    if field_id:
        farm = db.query(Farm).filter(Farm.user_id == current_user.id).first()
        if farm:
            field = db.query(Field).filter(
                Field.id == field_id,
                Field.farm_id == farm.id
            ).first()
            if field:
                query = query.filter(CropCalendar.field_id == field_id)
    
    if activity_type:
        query = query.filter(CropCalendar.activity_type == activity_type)
    
    if upcoming_only:
        query = query.filter(
            CropCalendar.is_completed == False,
            CropCalendar.scheduled_date >= datetime.utcnow()
        )
    
    tasks = query.order_by(CropCalendar.scheduled_date).all()
    return tasks


@router.get("/upcoming", response_model=List[CalendarTaskResponse])
async def get_upcoming_tasks(
    days: int = 7,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get upcoming tasks in the next N days"""
    end_date = datetime.utcnow() + timedelta(days=days)
    tasks = db.query(CropCalendar).filter(
        CropCalendar.user_id == current_user.id,
        CropCalendar.is_completed == False,
        CropCalendar.scheduled_date >= datetime.utcnow(),
        CropCalendar.scheduled_date <= end_date
    ).order_by(CropCalendar.scheduled_date).all()
    
    return tasks


@router.post("/{task_id}/complete")
async def complete_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Mark a task as completed"""
    task = db.query(CropCalendar).filter(
        CropCalendar.id == task_id,
        CropCalendar.user_id == current_user.id
    ).first()
    
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    task.is_completed = True
    task.completed_date = datetime.utcnow()
    db.commit()
    return {"message": "Task marked as completed"}


@router.put("/{task_id}", response_model=CalendarTaskResponse)
async def update_task(
    task_id: int,
    task: CalendarTaskCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Update a calendar task"""
    db_task = db.query(CropCalendar).filter(
        CropCalendar.id == task_id,
        CropCalendar.user_id == current_user.id
    ).first()
    
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    for key, value in task.dict().items():
        setattr(db_task, key, value)
    
    db.commit()
    db.refresh(db_task)
    return db_task


@router.delete("/{task_id}")
async def delete_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Delete a calendar task"""
    task = db.query(CropCalendar).filter(
        CropCalendar.id == task_id,
        CropCalendar.user_id == current_user.id
    ).first()
    
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    db.delete(task)
    db.commit()
    return {"message": "Task deleted successfully"}

