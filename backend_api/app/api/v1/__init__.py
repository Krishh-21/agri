"""
API v1 router
"""
from fastapi import APIRouter
from app.api.v1.endpoints import (
    crops, fields, auth, admin, yield_pred, price_forecast, stats,
    dashboard, history, expenses, weather, calendar, pest_disease,
    fertilizer, irrigation, forum, notifications, knowledge, export,
    fields_enhanced, analytics, disease_detection
)

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["Authentication"])
api_router.include_router(fields.router, prefix="/fields", tags=["Fields"])
api_router.include_router(crops.router, prefix="/crops", tags=["Crop Recommendation"])
api_router.include_router(yield_pred.router, prefix="/yield", tags=["Yield Prediction"])
api_router.include_router(price_forecast.router, prefix="/price", tags=["Price Forecasting"])
api_router.include_router(admin.router, prefix="/admin", tags=["Admin"])
api_router.include_router(stats.router, prefix="", tags=["Statistics"])
api_router.include_router(dashboard.router, prefix="/dashboard", tags=["Dashboard"])
api_router.include_router(history.router, prefix="/history", tags=["Crop History"])
api_router.include_router(expenses.router, prefix="/expenses", tags=["Expenses"])
api_router.include_router(weather.router, prefix="/weather", tags=["Weather"])
api_router.include_router(calendar.router, prefix="/calendar", tags=["Calendar"])
api_router.include_router(pest_disease.router, prefix="/pest-disease", tags=["Pest & Disease"])
api_router.include_router(fertilizer.router, prefix="/fertilizer", tags=["Fertilizer"])
api_router.include_router(irrigation.router, prefix="/irrigation", tags=["Irrigation"])
api_router.include_router(forum.router, prefix="/forum", tags=["Forum"])
api_router.include_router(notifications.router, prefix="/notifications", tags=["Notifications"])
api_router.include_router(knowledge.router, prefix="/knowledge", tags=["Knowledge Base"])
api_router.include_router(export.router, prefix="/export", tags=["Data Export/Import"])
api_router.include_router(fields_enhanced.router, prefix="/fields", tags=["Fields Enhanced"])
api_router.include_router(analytics.router, prefix="/analytics", tags=["Analytics"])
api_router.include_router(disease_detection.router, prefix="/disease-detection", tags=["Disease Detection"])

