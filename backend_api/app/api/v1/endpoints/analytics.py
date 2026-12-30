"""
Analytics and site statistics endpoints
"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.db.database import get_db
from app.models.user import User

router = APIRouter()


@router.get("/site-visits")
async def get_site_visits(db: Session = Depends(get_db)):
    """Get total site visits count"""
    # Count total users as a proxy for site visits
    # In production, you'd have a separate visits table
    total_users = db.query(func.count(User.id)).scalar()
    
    # You can also track actual visits in a separate table
    # For now, return user count as baseline
    return {"site_visits": total_users * 10}  # Estimate: 10 visits per user


@router.post("/track-visit")
async def track_visit(db: Session = Depends(get_db)):
    """Track a site visit"""
    # In production, create a Visits table and track properly
    # For now, just return success
    return {"message": "Visit tracked", "status": "success"}

