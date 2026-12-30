import pickle
import os

model_path = 'ml_models/price_forecasting.pkl'
print(f"Checking model at: {os.path.abspath(model_path)}")
print(f"File exists: {os.path.exists(model_path)}")

if os.path.exists(model_path):
    try:
        with open(model_path, 'rb') as f:
            data = pickle.load(f)
        print(f"\nKeys in model data: {list(data.keys())}")
        
        if 'commodities' in data:
            print(f"Commodities: {data['commodities']}")
        
        if 'prophet_models' in data:
            print(f"Prophet models keys: {list(data['prophet_models'].keys())}")
            
        # Try to load the model
        from backend.models.price_forecasting import PriceForecastingModel
        model = PriceForecastingModel()
        model.load_model()
        print(f"\nModel loaded successfully")
        print(f"Model commodities: {model.commodities}")
        
        # Try to forecast for 'Rice' (capital R)
        try:
            forecast = model.forecast('Rice', periods=6)
            print(f"\nForecast for 'Rice': Success")
            print(f"Forecast shape: {forecast.shape}")
        except Exception as e:
            print(f"\nForecast for 'Rice' failed: {e}")
            
        # Try to forecast for 'rice' (lowercase)
        try:
            forecast = model.forecast('rice', periods=6)
            print(f"\nForecast for 'rice': Success")
            print(f"Forecast shape: {forecast.shape}")
        except Exception as e:
            print(f"\nForecast for 'rice' failed: {e}")
            
    except Exception as e:
        print(f"Error loading model: {e}")
        import traceback
        traceback.print_exc()