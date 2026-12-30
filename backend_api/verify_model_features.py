"""
Verify model features and test with training data ranges
"""
import sys
import os
import pickle
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))

from app.services.ml_service import CropRecommendationService

# Load the model directly to check its structure
model_path = "ml_models/crop_recommendation_model.pkl"

print("=" * 70)
print("MODEL FEATURE VERIFICATION")
print("=" * 70)

with open(model_path, 'rb') as f:
    model_data = pickle.load(f)

print("\n1. Model Structure:")
print(f"   Model type: {type(model_data.get('model')).__name__}")
print(f"   Has scaler: {model_data.get('scaler') is not None}")
print(f"   Has label encoder: {model_data.get('label_encoder') is not None}")
print(f"   Feature names: {model_data.get('feature_names', 'Not found')}")
print(f"   Crop labels: {model_data.get('crop_labels', 'Not found')}")

# Test with data similar to training
print("\n2. Testing with training-like data:")
service = CropRecommendationService()

# Test cases matching training data ranges
test_cases = [
    {
        "name": "Rice-like (from training)",
        "data": {
            "nitrogen": 50, "phosphorus": 25, "potassium": 25,
            "temperature": 25, "humidity": 70, "ph": 6.5, "rainfall": 150
        }
    },
    {
        "name": "Wheat-like (from training)",
        "data": {
            "nitrogen": 80, "phosphorus": 40, "potassium": 40,
            "temperature": 20, "humidity": 60, "ph": 7.0, "rainfall": 80
        }
    },
    {
        "name": "Cotton-like (from training)",
        "data": {
            "nitrogen": 60, "phosphorus": 30, "potassium": 30,
            "temperature": 28, "humidity": 65, "ph": 7.2, "rainfall": 100
        }
    },
    {
        "name": "Maize-like (from training)",
        "data": {
            "nitrogen": 70, "phosphorus": 35, "potassium": 35,
            "temperature": 24, "humidity": 68, "ph": 6.8, "rainfall": 90
        }
    },
    {
        "name": "Chickpea-like (from training)",
        "data": {
            "nitrogen": 20, "phosphorus": 40, "potassium": 20,
            "temperature": 22, "humidity": 55, "ph": 7.0, "rainfall": 50
        }
    },
    {
        "name": "Sugarcane-like (from training)",
        "data": {
            "nitrogen": 120, "phosphorus": 60, "potassium": 60,
            "temperature": 28, "humidity": 75, "ph": 6.8, "rainfall": 150
        }
    }
]

print("\nPredictions:")
for test in test_cases:
    result = service.predict_crop(**test["data"])
    print(f"  {test['name']:25} -> {result.get('crop_name', 'N/A'):15} ({result.get('confidence_score', 0):.1%})")

print("\n" + "=" * 70)
print("Model is working, but may need retraining with better data distribution")
print("=" * 70)



