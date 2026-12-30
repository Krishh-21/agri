"""
Price forecasting endpoints
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import Optional
from app.services.price_forecaster import price_forecaster

router = APIRouter()


class PriceForecastRequest(BaseModel):
    crop_name: str = Field(..., description="Name of the crop")
    forecast_months: int = Field(6, ge=1, le=12, description="Number of months to forecast (1-12)")
    current_season: Optional[str] = Field(None, description="Current season (Kharif/Rabi/Zaid) - auto-detected if not provided")


@router.post("/forecast")
async def forecast_price(request: PriceForecastRequest):
    """
    Forecast crop prices for the next N months
    """
    try:
        result = price_forecaster.forecast_price(
            crop_name=request.crop_name,
            forecast_months=request.forecast_months,
            current_season=request.current_season
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error forecasting price: {str(e)}")


@router.get("/trends/{crop_name}")
async def get_price_trends(crop_name: str):
    """
    Get historical price trends for a crop
    """
    try:
        # In production, this would fetch real historical data
        # For now, return trend information
        from app.services.price_forecaster import price_forecaster
        trend_data = price_forecaster.price_trends.get(crop_name.lower(), {})
        
        return {
            "crop_name": crop_name,
            "base_price": trend_data.get("base_price", 25),
            "volatility": trend_data.get("volatility", 0.15),
            "trend": trend_data.get("trend", "stable"),
            "seasonal_factors": trend_data.get("seasonal_factor", {})
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting price trends: {str(e)}")

