"""Test price forecasting"""
from app.services.price_forecaster import price_forecaster

result = price_forecaster.forecast_price('rice', 6)
print(f"Test forecast: {result['crop_name']} - Avg price: ₹{result['statistics']['average_price']}/kg")
print(f"Trend: {result['market_analysis']['trend_direction']}")
print(f"Best month: {result['market_analysis']['best_selling_month']}")
print("✅ Price forecasting working!")



