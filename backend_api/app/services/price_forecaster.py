"""
Price forecasting service for agricultural commodities
"""
import numpy as np
from typing import Dict, List, Optional
from datetime import datetime, timedelta
from app.services.indian_crops import get_crop_info


class PriceForecaster:
    """Service for forecasting crop prices"""
    
    def __init__(self):
        # Historical price trends (simulated - in production, use real market data)
        self.price_trends = self._initialize_price_trends()
    
    def _initialize_price_trends(self) -> Dict:
        """Initialize price trends based on historical patterns"""
        return {
            "rice": {
                "base_price": 30,
                "seasonal_factor": {"Kharif": 1.1, "Rabi": 0.95, "Zaid": 1.05},
                "volatility": 0.15,
                "trend": "stable"
            },
            "wheat": {
                "base_price": 25,
                "seasonal_factor": {"Kharif": 0.9, "Rabi": 1.15, "Zaid": 1.0},
                "volatility": 0.12,
                "trend": "increasing"
            },
            "maize": {
                "base_price": 20,
                "seasonal_factor": {"Kharif": 1.05, "Rabi": 0.98, "Zaid": 1.02},
                "volatility": 0.18,
                "trend": "volatile"
            },
            "cotton": {
                "base_price": 150,
                "seasonal_factor": {"Kharif": 1.0, "Rabi": 0.95, "Zaid": 1.05},
                "volatility": 0.20,
                "trend": "volatile"
            },
            "chickpea": {
                "base_price": 60,
                "seasonal_factor": {"Kharif": 0.95, "Rabi": 1.1, "Zaid": 1.0},
                "volatility": 0.16,
                "trend": "stable"
            },
            "sugarcane": {
                "base_price": 3,
                "seasonal_factor": {"Kharif": 1.0, "Rabi": 1.0, "Zaid": 1.0},
                "volatility": 0.10,
                "trend": "stable"
            },
            "potato": {
                "base_price": 15,
                "seasonal_factor": {"Kharif": 1.2, "Rabi": 0.85, "Zaid": 1.1},
                "volatility": 0.25,
                "trend": "highly_volatile"
            },
            "tomato": {
                "base_price": 25,
                "seasonal_factor": {"Kharif": 1.15, "Rabi": 0.9, "Zaid": 1.2},
                "volatility": 0.30,
                "trend": "highly_volatile"
            },
            "groundnut": {
                "base_price": 50,
                "seasonal_factor": {"Kharif": 1.0, "Rabi": 1.05, "Zaid": 0.95},
                "volatility": 0.14,
                "trend": "stable"
            },
            "soybean": {
                "base_price": 45,
                "seasonal_factor": {"Kharif": 1.0, "Rabi": 1.08, "Zaid": 0.97},
                "volatility": 0.17,
                "trend": "increasing"
            }
        }
    
    def forecast_price(
        self,
        crop_name: str,
        forecast_months: int = 6,
        current_season: Optional[str] = None
    ) -> Dict:
        """
        Forecast crop prices for the next N months using real market data
        
        Args:
            crop_name: Name of the crop
            forecast_months: Number of months to forecast (1-12)
            current_season: Current season (Kharif/Rabi/Zaid) - auto-detected if not provided
        
        Returns:
            Dictionary with price forecasts and analysis based on real market data
        """
        # Use real price forecaster
        from app.services.real_price_forecaster import real_price_forecaster
        return real_price_forecaster.forecast_price(
            crop_name=crop_name,
            forecast_months=forecast_months,
            current_season=current_season
        )
    
    def _legacy_forecast_price(
        self,
        crop_name: str,
        forecast_months: int = 6,
        current_season: Optional[str] = None
    ) -> Dict:
        """
        Legacy forecast method (kept for reference)
        Now redirects to real_price_forecaster
        """
        crop_lower = crop_name.lower()
        crop_info = get_crop_info(crop_lower)
        
        # Get price trend data
        trend_data = self.price_trends.get(crop_lower, {
            "base_price": 25,
            "seasonal_factor": {"Kharif": 1.0, "Rabi": 1.0, "Zaid": 1.0},
            "volatility": 0.15,
            "trend": "stable"
        })
        
        base_price = trend_data["base_price"]
        volatility = trend_data["volatility"]
        trend = trend_data["trend"]
        seasonal_factors = trend_data["seasonal_factor"]
        
        # Determine current season if not provided
        if not current_season:
            current_season = self._get_current_season()
        
        # Get MSP if available
        msp = crop_info.get("msp_2024")
        
        # Generate monthly forecasts
        forecasts = []
        current_date = datetime.now()
        
        for month_offset in range(forecast_months):
            forecast_date = current_date + timedelta(days=30 * month_offset)
            month_season = self._get_season_for_date(forecast_date)
            
            # Base price with seasonal adjustment
            seasonal_factor = seasonal_factors.get(month_season, 1.0)
            seasonal_price = base_price * seasonal_factor
            
            # Apply trend
            trend_factor = self._get_trend_factor(trend, month_offset)
            trended_price = seasonal_price * trend_factor
            
            # Market price (supply/demand already factored in via real market data)
            market_price = trended_price
            
            # Add volatility (random variation)
            volatility_factor = 1.0 + np.random.normal(0, volatility / 3)
            final_price = market_price * volatility_factor
            
            # Ensure price doesn't go below MSP (if available)
            if msp:
                # MSP is per quintal, convert to per kg
                msp_per_kg = msp / 100
                final_price = max(final_price, msp_per_kg * 0.9)  # Allow 10% below MSP
            
            # Clamp price to reasonable range
            final_price = max(base_price * 0.5, min(final_price, base_price * 2.0))
            
            forecasts.append({
                "month": forecast_date.strftime("%B %Y"),
                "month_number": forecast_date.month,
                "season": month_season,
                "predicted_price": round(final_price, 2),
                "confidence": self._calculate_price_confidence(volatility, month_offset)
            })
        
        # Calculate statistics
        prices = [f["predicted_price"] for f in forecasts]
        avg_price = np.mean(prices)
        min_price = min(prices)
        max_price = max(prices)
        price_change = ((prices[-1] - prices[0]) / prices[0] * 100) if prices[0] > 0 else 0
        
        # Market analysis
        analysis = self._analyze_price_trend(forecasts, base_price, msp)
        
        return {
            "crop_name": crop_name,
            "crop_name_hindi": crop_info.get("hindi", crop_name),
            "base_price": base_price,
            "msp_2024": msp,
            "forecast_period_months": forecast_months,
            "forecasts": forecasts,
            "statistics": {
                "average_price": round(avg_price, 2),
                "minimum_price": round(min_price, 2),
                "maximum_price": round(max_price, 2),
                "price_change_percent": round(price_change, 2),
                "volatility": round(volatility * 100, 1)
            },
            "market_analysis": analysis,
            "recommendations": self._get_price_recommendations(forecasts, analysis, msp)
        }
    
    def _get_current_season(self) -> str:
        """Get current season based on date"""
        month = datetime.now().month
        if month in [6, 7, 8, 9, 10]:
            return "Kharif"
        elif month in [11, 12, 1, 2, 3]:
            return "Rabi"
        else:
            return "Zaid"
    
    def _get_season_for_date(self, date: datetime) -> str:
        """Get season for a specific date"""
        month = date.month
        if month in [6, 7, 8, 9, 10]:
            return "Kharif"
        elif month in [11, 12, 1, 2, 3]:
            return "Rabi"
        else:
            return "Zaid"
    
    def _get_trend_factor(self, trend: str, months_ahead: int) -> float:
        """Calculate trend factor based on trend type"""
        if trend == "increasing":
            return 1.0 + (months_ahead * 0.01)  # 1% increase per month
        elif trend == "decreasing":
            return 1.0 - (months_ahead * 0.008)  # 0.8% decrease per month
        elif trend == "volatile":
            return 1.0 + np.sin(months_ahead * np.pi / 6) * 0.05  # Cyclical
        elif trend == "highly_volatile":
            return 1.0 + np.sin(months_ahead * np.pi / 3) * 0.1  # More cyclical
        else:  # stable
            return 1.0
    
    def _calculate_price_confidence(self, volatility: float, months_ahead: int) -> float:
        """Calculate confidence in price prediction"""
        # Confidence decreases with time and volatility
        base_confidence = 0.85
        time_decay = months_ahead * 0.05
        volatility_penalty = volatility * 0.3
        confidence = base_confidence - time_decay - volatility_penalty
        return max(0.5, min(confidence, 0.95))
    
    def _analyze_price_trend(self, forecasts: List[Dict], base_price: float, msp: Optional[float]) -> Dict:
        """Analyze price trend and provide insights"""
        prices = [f["predicted_price"] for f in forecasts]
        avg_price = np.mean(prices)
        
        # Determine trend direction
        if prices[-1] > prices[0] * 1.05:
            trend_direction = "increasing"
            trend_strength = "strong"
        elif prices[-1] > prices[0] * 1.02:
            trend_direction = "increasing"
            trend_strength = "moderate"
        elif prices[-1] < prices[0] * 0.95:
            trend_direction = "decreasing"
            trend_strength = "strong"
        elif prices[-1] < prices[0] * 0.98:
            trend_direction = "decreasing"
            trend_strength = "moderate"
        else:
            trend_direction = "stable"
            trend_strength = "moderate"
        
        # Best time to sell
        best_month = max(forecasts, key=lambda x: x["predicted_price"])
        worst_month = min(forecasts, key=lambda x: x["predicted_price"])
        
        # Compare with MSP
        msp_comparison = None
        if msp:
            msp_per_kg = msp / 100
            if avg_price >= msp_per_kg:
                msp_comparison = "above_msp"
            elif avg_price >= msp_per_kg * 0.95:
                msp_comparison = "near_msp"
            else:
                msp_comparison = "below_msp"
        
        return {
            "trend_direction": trend_direction,
            "trend_strength": trend_strength,
            "average_vs_base": round((avg_price / base_price - 1) * 100, 1),
            "best_selling_month": best_month["month"],
            "best_selling_price": best_month["predicted_price"],
            "worst_selling_month": worst_month["month"],
            "worst_selling_price": worst_month["predicted_price"],
            "msp_comparison": msp_comparison,
            "market_outlook": self._get_market_outlook(trend_direction, avg_price, base_price, msp)
        }
    
    def _get_market_outlook(self, trend: str, avg_price: float, base_price: float, msp: Optional[float]) -> str:
        """Get market outlook description"""
        if trend == "increasing":
            if msp and avg_price > msp / 100:
                return "Favorable market conditions. Prices are increasing and above MSP. Good time for selling."
            else:
                return "Prices are increasing. Monitor market closely for optimal selling time."
        elif trend == "decreasing":
            return "Prices are declining. Consider selling early or storing if storage facilities available."
        else:
            if msp and avg_price > msp / 100:
                return "Stable market with prices above MSP. Good for consistent income."
            else:
                return "Market is stable. Plan sales based on your financial needs."
    
    def _get_price_recommendations(
        self,
        forecasts: List[Dict],
        analysis: Dict,
        msp: Optional[float]
    ) -> List[str]:
        """Get recommendations based on price forecast"""
        recommendations = []
        
        # Best selling time
        recommendations.append(
            f"Best time to sell: {analysis['best_selling_month']} "
            f"(Expected price: ₹{analysis['best_selling_price']}/kg)"
        )
        
        # Trend-based recommendations
        if analysis["trend_direction"] == "increasing":
            recommendations.append(
                "Prices are expected to increase. Consider delaying sales if storage is available."
            )
        elif analysis["trend_direction"] == "decreasing":
            recommendations.append(
                "Prices are expected to decrease. Consider selling early to maximize returns."
            )
        
        # MSP recommendations
        if msp:
            msp_per_kg = msp / 100
            avg_price = np.mean([f["predicted_price"] for f in forecasts])
            if avg_price < msp_per_kg * 0.95:
                recommendations.append(
                    f"Average forecasted price (₹{avg_price:.2f}/kg) is below MSP (₹{msp_per_kg:.2f}/kg). "
                    "Consider selling through government procurement channels."
                )
            elif avg_price >= msp_per_kg:
                recommendations.append(
                    f"Average forecasted price (₹{avg_price:.2f}/kg) is above MSP. "
                    "Market prices are favorable."
                )
        
        # Volatility warning
        prices = [f["predicted_price"] for f in forecasts]
        price_range = max(prices) - min(prices)
        if price_range > np.mean(prices) * 0.2:
            recommendations.append(
                "High price volatility expected. Monitor market closely and consider selling in multiple batches."
            )
        
        return recommendations


price_forecaster = PriceForecaster()

