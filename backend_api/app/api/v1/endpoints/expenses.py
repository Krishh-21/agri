"""
Expense Tracking endpoints
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func, and_
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime, timedelta
from app.db.database import get_db
from app.models.user import User
from app.models.farm import Farm, Field
from app.models.extended import Expense
from app.api.v1.endpoints.auth import get_current_user

router = APIRouter()


class ExpenseCreate(BaseModel):
    field_id: Optional[int] = None
    crop_id: Optional[int] = None
    category: str
    description: str
    amount: float
    date: datetime
    payment_method: Optional[str] = None
    receipt_url: Optional[str] = None


class ExpenseResponse(BaseModel):
    id: int
    field_id: Optional[int]
    crop_id: Optional[int]
    category: str
    description: str
    amount: float
    date: datetime
    payment_method: Optional[str]
    receipt_url: Optional[str]
    created_at: datetime
    
    class Config:
        from_attributes = True


@router.post("/", response_model=ExpenseResponse)
async def create_expense(
    expense: ExpenseCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Create a new expense record"""
    # Verify field belongs to user if provided
    if expense.field_id:
        farm = db.query(Farm).filter(Farm.user_id == current_user.id).first()
        if farm:
            field = db.query(Field).filter(
                Field.id == expense.field_id,
                Field.farm_id == farm.id
            ).first()
            if not field:
                raise HTTPException(status_code=404, detail="Field not found")
    
    db_expense = Expense(
        user_id=current_user.id,
        **expense.dict()
    )
    db.add(db_expense)
    db.commit()
    db.refresh(db_expense)
    return db_expense


@router.get("/", response_model=List[ExpenseResponse])
async def get_expenses(
    field_id: Optional[int] = None,
    category: Optional[str] = None,
    start_date: Optional[datetime] = None,
    end_date: Optional[datetime] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get expenses for the current user"""
    query = db.query(Expense).filter(Expense.user_id == current_user.id)
    
    if field_id:
        farm = db.query(Farm).filter(Farm.user_id == current_user.id).first()
        if farm:
            field = db.query(Field).filter(
                Field.id == field_id,
                Field.farm_id == farm.id
            ).first()
            if field:
                query = query.filter(Expense.field_id == field_id)
    
    if category:
        query = query.filter(Expense.category == category)
    
    if start_date:
        query = query.filter(Expense.date >= start_date)
    
    if end_date:
        query = query.filter(Expense.date <= end_date)
    
    expenses = query.order_by(Expense.date.desc()).all()
    return expenses


@router.get("/stats/summary", response_model=dict)
async def get_expense_summary(
    months: int = 6,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get expense summary statistics"""
    start_date = datetime.utcnow() - timedelta(days=months * 30)
    
    total = db.query(func.sum(Expense.amount)).filter(
        and_(
            Expense.user_id == current_user.id,
            Expense.date >= start_date
        )
    ).scalar() or 0.0
    
    # By category
    by_category = db.query(
        Expense.category,
        func.sum(Expense.amount).label('total')
    ).filter(
        and_(
            Expense.user_id == current_user.id,
            Expense.date >= start_date
        )
    ).group_by(Expense.category).all()
    
    # Monthly breakdown
    monthly = db.query(
        func.strftime('%Y-%m', Expense.date).label('month'),
        func.sum(Expense.amount).label('total')
    ).filter(
        and_(
            Expense.user_id == current_user.id,
            Expense.date >= start_date
        )
    ).group_by(func.strftime('%Y-%m', Expense.date)).order_by(func.strftime('%Y-%m', Expense.date)).all()
    
    return {
        "total": float(total),
        "by_category": [{"category": c.category, "amount": float(c.total)} for c in by_category],
        "monthly": [{"month": m.month, "amount": float(m.total)} for m in monthly]
    }


@router.get("/{expense_id}", response_model=ExpenseResponse)
async def get_expense(
    expense_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get a specific expense"""
    expense = db.query(Expense).filter(
        Expense.id == expense_id,
        Expense.user_id == current_user.id
    ).first()
    
    if not expense:
        raise HTTPException(status_code=404, detail="Expense not found")
    
    return expense


@router.put("/{expense_id}", response_model=ExpenseResponse)
async def update_expense(
    expense_id: int,
    expense: ExpenseCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Update an expense"""
    db_expense = db.query(Expense).filter(
        Expense.id == expense_id,
        Expense.user_id == current_user.id
    ).first()
    
    if not db_expense:
        raise HTTPException(status_code=404, detail="Expense not found")
    
    for key, value in expense.dict().items():
        setattr(db_expense, key, value)
    
    db.commit()
    db.refresh(db_expense)
    return db_expense


@router.delete("/{expense_id}")
async def delete_expense(
    expense_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Delete an expense"""
    expense = db.query(Expense).filter(
        Expense.id == expense_id,
        Expense.user_id == current_user.id
    ).first()
    
    if not expense:
        raise HTTPException(status_code=404, detail="Expense not found")
    
    db.delete(expense)
    db.commit()
    return {"message": "Expense deleted successfully"}

