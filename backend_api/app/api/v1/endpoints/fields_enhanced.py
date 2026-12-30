"""
Enhanced Fields endpoints - Field Notes and Photos
"""
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
import os
import shutil
from app.db.database import get_db
from app.models.user import User
from app.models.farm import Farm, Field
from app.models.extended import FieldNote, FieldPhoto
from app.api.v1.endpoints.auth import get_current_user

router = APIRouter()

# Create uploads directory if it doesn't exist
UPLOAD_DIR = "uploads/field_photos"
os.makedirs(UPLOAD_DIR, exist_ok=True)


class FieldNoteCreate(BaseModel):
    field_id: int
    title: str
    content: str
    note_date: datetime
    tags: Optional[str] = None


class FieldNoteResponse(BaseModel):
    id: int
    field_id: int
    title: str
    content: str
    note_date: datetime
    tags: Optional[str]
    created_at: datetime
    
    class Config:
        from_attributes = True


class FieldPhotoResponse(BaseModel):
    id: int
    field_id: int
    photo_url: str
    caption: Optional[str]
    photo_date: datetime
    created_at: datetime
    
    class Config:
        from_attributes = True


@router.post("/notes", response_model=FieldNoteResponse)
async def create_field_note(
    note: FieldNoteCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Create a field note"""
    # Verify field belongs to user
    farm = db.query(Farm).filter(Farm.user_id == current_user.id).first()
    if not farm:
        raise HTTPException(status_code=404, detail="Farm not found")
    
    field = db.query(Field).filter(
        Field.id == note.field_id,
        Field.farm_id == farm.id
    ).first()
    if not field:
        raise HTTPException(status_code=404, detail="Field not found")
    
    db_note = FieldNote(
        user_id=current_user.id,
        **note.dict()
    )
    db.add(db_note)
    db.commit()
    db.refresh(db_note)
    return db_note


@router.get("/notes/{field_id}", response_model=List[FieldNoteResponse])
async def get_field_notes(
    field_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get notes for a field"""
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
    
    notes = db.query(FieldNote).filter(
        FieldNote.field_id == field_id,
        FieldNote.user_id == current_user.id
    ).order_by(FieldNote.note_date.desc()).all()
    
    return notes


@router.post("/photos/{field_id}", response_model=FieldPhotoResponse)
async def upload_field_photo(
    field_id: int,
    file: UploadFile = File(...),
    caption: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Upload a photo for a field"""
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
    
    # Save file
    file_ext = file.filename.split('.')[-1] if '.' in file.filename else 'jpg'
    filename = f"{field_id}_{current_user.id}_{datetime.utcnow().timestamp()}.{file_ext}"
    filepath = os.path.join(UPLOAD_DIR, filename)
    
    with open(filepath, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    photo_url = f"/uploads/field_photos/{filename}"
    
    # Save to database
    db_photo = FieldPhoto(
        field_id=field_id,
        user_id=current_user.id,
        photo_url=photo_url,
        caption=caption,
        photo_date=datetime.utcnow()
    )
    db.add(db_photo)
    db.commit()
    db.refresh(db_photo)
    
    return db_photo


@router.get("/photos/{field_id}", response_model=List[FieldPhotoResponse])
async def get_field_photos(
    field_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get photos for a field"""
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
    
    photos = db.query(FieldPhoto).filter(
        FieldPhoto.field_id == field_id,
        FieldPhoto.user_id == current_user.id
    ).order_by(FieldPhoto.photo_date.desc()).all()
    
    return photos

