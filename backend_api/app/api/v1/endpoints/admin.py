"""
Admin endpoints for user management
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from pydantic import BaseModel
from app.db.database import get_db
from app.models.user import User

router = APIRouter()


class UserInfo(BaseModel):
    id: int
    username: str
    email: str
    full_name: str = None
    is_active: bool
    is_farmer: bool
    created_at: str
    
    class Config:
        from_attributes = True


@router.get("/users", response_model=List[UserInfo])
async def list_all_users(db: Session = Depends(get_db)):
    """
    List all registered users
    
    NOTE: Passwords are hashed and cannot be retrieved.
    This is a security feature - passwords are one-way encrypted.
    """
    users = db.query(User).all()
    
    user_list = []
    for user in users:
        user_list.append({
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "full_name": user.full_name,
            "is_active": user.is_active,
            "is_farmer": user.is_farmer,
            "created_at": user.created_at.isoformat() if user.created_at else None
        })
    
    return user_list


@router.get("/users/count")
async def get_user_count(db: Session = Depends(get_db)):
    """Get total number of registered users"""
    count = db.query(User).count()
    return {"total_users": count}


@router.get("/users/{user_id}", response_model=UserInfo)
async def get_user(user_id: int, db: Session = Depends(get_db)):
    """Get specific user information"""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    return {
        "id": user.id,
        "username": user.username,
        "email": user.email,
        "full_name": user.full_name,
        "is_active": user.is_active,
        "is_farmer": user.is_farmer,
        "created_at": user.created_at.isoformat() if user.created_at else None
    }



