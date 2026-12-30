#!/usr/bin/env python3
"""Test the yield prediction API endpoint directly"""

import requests
import json
import time

def test_yield_prediction_api():
    """Test the yield prediction API endpoint"""
    base_url = "http://localhost:8000"
    
    # First, check if server is running
    try:
        health_response = requests.get(f"{base_url}/api/health", timeout=5)
        print(f"Health check status: {health_response.status_code}")
        if health_response.status_code != 200:
            print("Server not running. Starting server...")
            return False
    except requests.exceptions.ConnectionError:
        print("Server not running. You need to start the server first.")
        print("Run: uvicorn backend.api.main:app --reload --host 0.0.0.0 --port 8000")
        return False
    
    # Test yield prediction endpoint
    payload = {
        "crop_type": "rice",
        "nitrogen": 120,
        "phosphorus": 45,
        "potassium": 60,
        "temperature": 28,
        "rainfall": 150,
        "soil_ph": 6.8,
        "organic_carbon": 0.9,
        "ndvi": 0.7,
        "evi": 0.6
    }
    
    try:
        response = requests.post(
            f"{base_url}/api/yield/predict",
            json=payload,
            timeout=10
        )
        
        print(f"Response status: {response.status_code}")
        print(f"Response headers: {dict(response.headers)}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"Success! Predicted yield: {data.get('predicted_yield_kg_per_ha')} kg/ha")
            print(f"Confidence interval: {data.get('confidence_interval')}")
            return True
        else:
            print(f"Error response: {response.text}")
            return False
            
    except requests.exceptions.ConnectionError as e:
        print(f"Connection error: {e}")
        return False
    except requests.exceptions.Timeout as e:
        print(f"Timeout error: {e}")
        return False
    except Exception as e:
        print(f"Unexpected error: {e}")
        return False

if __name__ == "__main__":
    print("Testing Yield Prediction API Endpoint")
    print("=" * 50)
    
    success = test_yield_prediction_api()
    
    if success:
        print("\n[OK] Yield prediction API endpoint is working correctly!")
    else:
        print("\n[FAIL] Yield prediction API endpoint test failed.")
        print("\nTroubleshooting steps:")
        print("1. Make sure the backend server is running:")
        print("   uvicorn backend.api.main:app --reload --host 0.0.0.0 --port 8000")
        print("2. Check if port 8000 is available")
        print("3. Verify the yield prediction model is trained:")
        print("   python backend/models/yield_prediction.py")
        print("4. Check the API endpoint implementation in backend/api/main.py")