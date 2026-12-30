import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

print("Testing fixes for ML models...")

# Test Yield Prediction Model
print("\n1. Testing Yield Prediction Model...")
try:
    from backend.models.yield_prediction import YieldPredictionModel
    yield_model = YieldPredictionModel()
    yield_model.load_model()
    
    test_features = {
        'crop_type': 'rice',
        'N': 120,
        'P': 45,
        'K': 60,
        'temperature': 28,
        'rainfall': 150,
        'soil_ph': 6.8,
        'organic_carbon': 0.9,
        'ndvi': 0.7,
        'evi': 0.6
    }
    prediction = yield_model.predict(test_features)
    interval = yield_model.predict_interval(test_features)
    
    print(f"   Predicted yield: {prediction:.2f} kg/ha")
    print(f"   Confidence interval: {interval}")
    print("   [OK] Yield prediction model working")
except Exception as e:
    print(f"   [FAIL] Yield prediction model failed: {e}")
    import traceback
    traceback.print_exc()

# Test Price Forecasting Model
print("\n2. Testing Price Forecasting Model...")
try:
    from backend.models.price_forecasting import PriceForecastingModel
    price_model = PriceForecastingModel()
    price_model.load_model()
    
    forecast = price_model.forecast('rice', 30)
    
    print(f"   Forecast keys: {list(forecast.keys())}")
    print(f"   Current price: {forecast.get('current_price', 'N/A')}")
    print("   [OK] Price forecasting model working")
except Exception as e:
    print(f"   [FAIL] Price forecasting model failed: {e}")
    import traceback
    traceback.print_exc()