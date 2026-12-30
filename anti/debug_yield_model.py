#!/usr/bin/env python3
"""Debug the yield prediction model"""

import sys
sys.path.append('.')
from backend.models.yield_prediction import YieldPredictionModel

def test_model_directly():
    """Test the yield prediction model directly"""
    print("Testing Yield Prediction Model Directly")
    print("=" * 50)
    
    try:
        # Load model
        model = YieldPredictionModel()
        model.load_model()
        print("Model loaded successfully")
        
        # Check if model has feature_names
        print(f"Feature names: {model.feature_names}")
        print(f"Number of features: {len(model.feature_names) if model.feature_names else 'None'}")
        
        # Test with sample features matching the training data format
        features = {
            'crop_encoded': 0,  # rice
            'soil_N': 120.0,
            'soil_P': 45.0,
            'soil_K': 60.0,
            'soil_pH': 6.8,
            'soil_OC': 0.9,
            'temperature': 28.0,
            'rainfall': 150.0,
            'ndvi': 0.7,
            'evi': 0.6,
            'irrigation_encoded': 2,
            'fertilizer_app': 100.0
        }
        
        print(f"\nTesting with features: {features}")
        
        # Try to predict
        prediction = model.predict(features)
        print(f"Prediction: {prediction}")
        print(f"Type of prediction: {type(prediction)}")
        
        if prediction == 0:
            print("WARNING: Prediction is 0, which suggests an issue")
            
            # Check if model is actually trained
            if model.model is None:
                print("ERROR: Model is None - not properly loaded")
            else:
                print(f"Model type: {type(model.model)}")
                print(f"Model params: {model.model.params if hasattr(model.model, 'params') else 'No params'}")
                
        else:
            print(f"SUCCESS: Predicted yield: {prediction} kg/ha")
            
    except Exception as e:
        print(f"ERROR: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_model_directly()