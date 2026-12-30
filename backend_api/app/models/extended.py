"""
Extended models for additional features
"""
from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime, Text, Boolean, JSON
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.db.database import Base


# Historical Data & Crop History
class CropHistory(Base):
    __tablename__ = "crop_history"
    
    id = Column(Integer, primary_key=True, index=True)
    field_id = Column(Integer, ForeignKey("fields.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    crop_name = Column(String, nullable=False)
    planting_date = Column(DateTime(timezone=True), nullable=True)
    harvest_date = Column(DateTime(timezone=True), nullable=True)
    predicted_yield = Column(Float, nullable=True)
    actual_yield = Column(Float, nullable=True)
    predicted_income = Column(Float, nullable=True)
    actual_income = Column(Float, nullable=True)
    notes = Column(Text, nullable=True)
    season = Column(String, nullable=True)  # Kharif, Rabi, etc.
    year = Column(Integer, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    field = relationship("Field", backref="crop_history")


# Expense Tracking
class Expense(Base):
    __tablename__ = "expenses"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    field_id = Column(Integer, ForeignKey("fields.id"), nullable=True)
    crop_id = Column(Integer, ForeignKey("crop_history.id"), nullable=True)
    category = Column(String, nullable=False)  # seeds, fertilizer, labor, equipment, irrigation, etc.
    description = Column(String, nullable=False)
    amount = Column(Float, nullable=False)
    date = Column(DateTime(timezone=True), nullable=False)
    payment_method = Column(String, nullable=True)  # cash, bank, digital
    receipt_url = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


# Weather Data
class WeatherData(Base):
    __tablename__ = "weather_data"
    
    id = Column(Integer, primary_key=True, index=True)
    field_id = Column(Integer, ForeignKey("fields.id"), nullable=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    location = Column(String, nullable=False)
    date = Column(DateTime(timezone=True), nullable=False)
    temperature = Column(Float, nullable=True)
    humidity = Column(Float, nullable=True)
    rainfall = Column(Float, nullable=True)
    wind_speed = Column(Float, nullable=True)
    weather_condition = Column(String, nullable=True)  # sunny, rainy, cloudy, etc.
    forecast_data = Column(JSON, nullable=True)  # Store forecast JSON
    created_at = Column(DateTime(timezone=True), server_default=func.now())


# Weather Alerts
class WeatherAlert(Base):
    __tablename__ = "weather_alerts"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    field_id = Column(Integer, ForeignKey("fields.id"), nullable=True)
    alert_type = Column(String, nullable=False)  # rain, drought, frost, storm, etc.
    severity = Column(String, nullable=False)  # low, medium, high, critical
    message = Column(Text, nullable=False)
    alert_date = Column(DateTime(timezone=True), nullable=False)
    is_read = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


# Crop Calendar
class CropCalendar(Base):
    __tablename__ = "crop_calendar"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    field_id = Column(Integer, ForeignKey("fields.id"), nullable=False)
    crop_name = Column(String, nullable=False)
    activity_type = Column(String, nullable=False)  # planting, fertilizing, irrigation, harvesting, etc.
    scheduled_date = Column(DateTime(timezone=True), nullable=False)
    completed_date = Column(DateTime(timezone=True), nullable=True)
    is_completed = Column(Boolean, default=False)
    notes = Column(Text, nullable=True)
    reminder_days = Column(Integer, default=7)  # Days before to send reminder
    created_at = Column(DateTime(timezone=True), server_default=func.now())


# Pest & Disease Management
class PestDisease(Base):
    __tablename__ = "pest_disease"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    field_id = Column(Integer, ForeignKey("fields.id"), nullable=False)
    crop_name = Column(String, nullable=False)
    type = Column(String, nullable=False)  # pest or disease
    name = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    severity = Column(String, nullable=False)  # low, medium, high
    detected_date = Column(DateTime(timezone=True), nullable=False)
    treatment = Column(Text, nullable=True)
    status = Column(String, nullable=False, default="active")  # active, treated, resolved
    image_url = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


# Fertilizer Recommendations
class FertilizerRecommendation(Base):
    __tablename__ = "fertilizer_recommendations"
    
    id = Column(Integer, primary_key=True, index=True)
    field_id = Column(Integer, ForeignKey("fields.id"), nullable=False)
    crop_name = Column(String, nullable=False)
    nitrogen_required = Column(Float, nullable=True)
    phosphorus_required = Column(Float, nullable=True)
    potassium_required = Column(Float, nullable=True)
    organic_alternatives = Column(Text, nullable=True)
    application_schedule = Column(JSON, nullable=True)
    estimated_cost = Column(Float, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


# Irrigation Management
class IrrigationRecord(Base):
    __tablename__ = "irrigation_records"
    
    id = Column(Integer, primary_key=True, index=True)
    field_id = Column(Integer, ForeignKey("fields.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    irrigation_date = Column(DateTime(timezone=True), nullable=False)
    water_amount_liters = Column(Float, nullable=True)
    irrigation_method = Column(String, nullable=True)  # drip, sprinkler, flood, etc.
    duration_minutes = Column(Integer, nullable=True)
    cost = Column(Float, nullable=True)
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


# Community Forum
class ForumPost(Base):
    __tablename__ = "forum_posts"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    title = Column(String, nullable=False)
    content = Column(Text, nullable=False)
    category = Column(String, nullable=True)  # crop, pest, general, etc.
    region = Column(String, nullable=True)
    crop_name = Column(String, nullable=True)
    upvotes = Column(Integer, default=0)
    views = Column(Integer, default=0)
    is_pinned = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())


class ForumComment(Base):
    __tablename__ = "forum_comments"
    
    id = Column(Integer, primary_key=True, index=True)
    post_id = Column(Integer, ForeignKey("forum_posts.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    content = Column(Text, nullable=False)
    upvotes = Column(Integer, default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    post = relationship("ForumPost", backref="comments")


# Notifications
class Notification(Base):
    __tablename__ = "notifications"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    type = Column(String, nullable=False)  # alert, reminder, update, etc.
    title = Column(String, nullable=False)
    message = Column(Text, nullable=False)
    link = Column(String, nullable=True)
    is_read = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


# Field Notes/Journal
class FieldNote(Base):
    __tablename__ = "field_notes"
    
    id = Column(Integer, primary_key=True, index=True)
    field_id = Column(Integer, ForeignKey("fields.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    title = Column(String, nullable=False)
    content = Column(Text, nullable=False)
    note_date = Column(DateTime(timezone=True), nullable=False)
    tags = Column(String, nullable=True)  # comma-separated tags
    created_at = Column(DateTime(timezone=True), server_default=func.now())


# Field Photos
class FieldPhoto(Base):
    __tablename__ = "field_photos"
    
    id = Column(Integer, primary_key=True, index=True)
    field_id = Column(Integer, ForeignKey("fields.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    photo_url = Column(String, nullable=False)
    caption = Column(String, nullable=True)
    photo_date = Column(DateTime(timezone=True), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


# Disease Detection Records
class DiseaseDetection(Base):
    __tablename__ = "disease_detections"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    field_id = Column(Integer, ForeignKey("fields.id"), nullable=True)
    crop_name = Column(String, nullable=False)
    image_url = Column(String, nullable=False)
    detected_disease = Column(String, nullable=True)  # Disease name if detected
    confidence = Column(Float, nullable=True)  # Confidence score (0-1)
    severity = Column(String, nullable=True)  # mild, moderate, severe
    recommendations = Column(Text, nullable=True)  # Treatment recommendations
    location = Column(String, nullable=True)  # GPS or location info
    detected_at = Column(DateTime(timezone=True), server_default=func.now())
    created_at = Column(DateTime(timezone=True), server_default=func.now())


# Knowledge Base Articles
class KnowledgeArticle(Base):
    __tablename__ = "knowledge_articles"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    content = Column(Text, nullable=False)
    category = Column(String, nullable=True)  # crop, pest, fertilizer, etc.
    tags = Column(String, nullable=True)
    author = Column(String, nullable=True)
    views = Column(Integer, default=0)
    is_featured = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


# User Preferences
class UserPreference(Base):
    __tablename__ = "user_preferences"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=False)
    language = Column(String, default="en")
    currency = Column(String, default="INR")
    measurement_unit = Column(String, default="metric")  # metric, imperial
    notification_enabled = Column(Boolean, default=True)
    email_notifications = Column(Boolean, default=True)
    sms_notifications = Column(Boolean, default=False)
    theme = Column(String, default="light")  # light, dark
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())


# Favorites
class FavoriteCrop(Base):
    __tablename__ = "favorite_crops"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    crop_name = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


# Market Prices
class MarketPrice(Base):
    __tablename__ = "market_prices"
    
    id = Column(Integer, primary_key=True, index=True)
    crop_name = Column(String, nullable=False)
    market_name = Column(String, nullable=False)
    location = Column(String, nullable=False)
    price_per_kg = Column(Float, nullable=False)
    date = Column(DateTime(timezone=True), nullable=False)
    source = Column(String, nullable=True)  # agmarknet, manual, etc.
    created_at = Column(DateTime(timezone=True), server_default=func.now())

