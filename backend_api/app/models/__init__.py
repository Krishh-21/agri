# Database models
from app.models.user import User
from app.models.farm import Farm, Field, CropRecommendation
from app.models.extended import (
    CropHistory, Expense, WeatherData, WeatherAlert, CropCalendar,
    PestDisease, FertilizerRecommendation, IrrigationRecord,
    ForumPost, ForumComment, Notification, FieldNote, FieldPhoto,
    KnowledgeArticle, UserPreference, FavoriteCrop, MarketPrice
)

