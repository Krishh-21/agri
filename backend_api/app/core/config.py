"""
Application configuration settings
"""
from secrets import token_urlsafe
from pydantic import Field
from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings"""
    
    # API Settings
    API_V1_STR: str = "/api/v1"
    PROJECT_NAME: str = "Agricultural Income Optimization System"
    
    # Database Settings
    DATABASE_URL: Optional[str] = "sqlite:///./agri_optimization.db"
    
    # ML Model Settings
    ML_MODEL_PATH: str = "ml_models/crop_recommendation_model.pkl"
    
    # Localization Settings
    CURRENCY: str = "INR"  # Indian Rupee
    CURRENCY_SYMBOL: str = "₹"
    LOCALE: str = "en-IN"  # Indian English locale
    
    # Security
    SECRET_KEY: str = Field(default_factory=lambda: token_urlsafe(48))
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # External APIs
    WEATHER_API_KEY: Optional[str] = None
    WEATHER_API_URL: str = "https://api.openweathermap.org/data/2.5"
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
