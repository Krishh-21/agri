"""
Dashboard and Analytics endpoints
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func, and_
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime, timedelta
from app.db.database import get_db
from app.models.user import User
from app.models.farm import Farm, Field, CropRecommendation
from app.models.extended import (
    CropHistory, Expense, WeatherData, WeatherAlert, CropCalendar, 
    IrrigationRecord, FieldNote, FieldPhoto
)
from app.api.v1.endpoints.auth import get_current_user

router = APIRouter()


class DashboardStats(BaseModel):
    total_fields: int
    total_farms: int
    total_expenses: float
    total_income: float
    active_crops: int
    upcoming_tasks: int
    weather_alerts: int
    recent_activities: List[Dict[str, Any]]


class ChartData(BaseModel):
    labels: List[str]
    data: List[float]
    label: str


@router.get("/stats", response_model=DashboardStats)
async def get_dashboard_stats(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get comprehensive dashboard statistics"""
    # Get user's farms
    farms = db.query(Farm).filter(Farm.user_id == current_user.id).all()
    farm_ids = [f.id for f in farms]
    
    # Get fields
    fields = db.query(Field).filter(Field.farm_id.in_(farm_ids)).all()
    field_ids = [f.id for f in fields]
    
    # Calculate expenses
    total_expenses = db.query(func.sum(Expense.amount)).filter(
        Expense.user_id == current_user.id
    ).scalar() or 0.0
    
    # Calculate income from crop history
    total_income = db.query(func.sum(CropHistory.actual_income)).filter(
        CropHistory.user_id == current_user.id
    ).scalar() or 0.0
    
    # Active crops (crop history without harvest date)
    active_crops = db.query(CropHistory).filter(
        and_(
            CropHistory.user_id == current_user.id,
            CropHistory.harvest_date.is_(None)
        )
    ).count()
    
    # Upcoming tasks (next 7 days)
    next_week = datetime.utcnow() + timedelta(days=7)
    upcoming_tasks = db.query(CropCalendar).filter(
        and_(
            CropCalendar.user_id == current_user.id,
            CropCalendar.is_completed == False,
            CropCalendar.scheduled_date <= next_week
        )
    ).count()
    
    # Weather alerts (unread)
    weather_alerts = db.query(WeatherAlert).filter(
        and_(
            WeatherAlert.user_id == current_user.id,
            WeatherAlert.is_read == False
        )
    ).count()
    
    # Recent activities (last 10)
    recent_activities = []
    
    # Recent crop history
    recent_crops = db.query(CropHistory).filter(
        CropHistory.user_id == current_user.id
    ).order_by(CropHistory.created_at.desc()).limit(5).all()
    
    for crop in recent_crops:
        recent_activities.append({
            "type": "crop",
            "title": f"Planted {crop.crop_name}",
            "date": crop.planting_date.isoformat() if crop.planting_date else crop.created_at.isoformat(),
            "field_id": crop.field_id
        })
    
    # Recent expenses
    recent_expenses = db.query(Expense).filter(
        Expense.user_id == current_user.id
    ).order_by(Expense.created_at.desc()).limit(3).all()
    
    for exp in recent_expenses:
        recent_activities.append({
            "type": "expense",
            "title": f"Expense: {exp.description}",
            "date": exp.date.isoformat() if exp.date else exp.created_at.isoformat(),
            "amount": exp.amount
        })
    
    # Sort by date
    recent_activities.sort(key=lambda x: x["date"], reverse=True)
    recent_activities = recent_activities[:10]
    
    return DashboardStats(
        total_fields=len(fields),
        total_farms=len(farms),
        total_expenses=float(total_expenses),
        total_income=float(total_income),
        active_crops=active_crops,
        upcoming_tasks=upcoming_tasks,
        weather_alerts=weather_alerts,
        recent_activities=recent_activities
    )


@router.get("/charts/yield-trend", response_model=ChartData)
async def get_yield_trend(
    months: int = 12,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get yield trend over time"""
    end_date = datetime.utcnow()
    start_date = end_date - timedelta(days=months * 30)
    
    history = db.query(CropHistory).filter(
        and_(
            CropHistory.user_id == current_user.id,
            CropHistory.harvest_date.isnot(None),
            CropHistory.harvest_date >= start_date
        )
    ).order_by(CropHistory.harvest_date).all()
    
    # Group by month
    monthly_data = {}
    for h in history:
        if h.harvest_date:
            month_key = h.harvest_date.strftime("%Y-%m")
            if month_key not in monthly_data:
                monthly_data[month_key] = []
            if h.actual_yield:
                monthly_data[month_key].append(h.actual_yield)
    
    labels = sorted(monthly_data.keys())
    data = [sum(monthly_data[m]) / len(monthly_data[m]) if monthly_data[m] else 0 
            for m in labels]
    
    return ChartData(labels=labels, data=data, label="Average Yield (kg/acre)")


@router.get("/charts/expense-breakdown", response_model=Dict[str, Any])
async def get_expense_breakdown(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get expense breakdown by category"""
    expenses = db.query(
        Expense.category,
        func.sum(Expense.amount).label('total')
    ).filter(
        Expense.user_id == current_user.id
    ).group_by(Expense.category).all()
    
    categories = [e.category for e in expenses]
    amounts = [float(e.total) for e in expenses]
    
    return {
        "labels": categories,
        "data": amounts,
        "label": "Expenses by Category"
    }


@router.get("/charts/income-vs-expense", response_model=Dict[str, Any])
async def get_income_vs_expense(
    months: int = 6,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get income vs expense comparison"""
    end_date = datetime.utcnow()
    start_date = end_date - timedelta(days=months * 30)
    
    # Monthly income - using SQLite-compatible date formatting
    from sqlalchemy import case, cast, String
    income_data = db.query(
        func.strftime('%Y-%m', CropHistory.harvest_date).label('month'),
        func.sum(CropHistory.actual_income).label('total')
    ).filter(
        and_(
            CropHistory.user_id == current_user.id,
            CropHistory.harvest_date.isnot(None),
            CropHistory.harvest_date >= start_date
        )
    ).group_by(func.strftime('%Y-%m', CropHistory.harvest_date)).all()
    
    # Monthly expenses - using SQLite-compatible date formatting
    expense_data = db.query(
        func.strftime('%Y-%m', Expense.date).label('month'),
        func.sum(Expense.amount).label('total')
    ).filter(
        and_(
            Expense.user_id == current_user.id,
            Expense.date >= start_date
        )
    ).group_by(func.strftime('%Y-%m', Expense.date)).all()
    
    # Combine data
    all_months = set()
    income_dict = {i.month: float(i.total) for i in income_data}
    expense_dict = {e.month: float(e.total) for e in expense_data}
    all_months.update(income_dict.keys())
    all_months.update(expense_dict.keys())
    
    labels = sorted(all_months)
    income_values = [income_dict.get(m, 0) for m in labels]
    expense_values = [expense_dict.get(m, 0) for m in labels]
    
    return {
        "labels": labels,
        "income": income_values,
        "expenses": expense_values
    }

