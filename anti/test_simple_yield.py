#!/usr/bin/env python3
"""Simple test for yield prediction API"""

import requests
import json

# Test the yield prediction endpoint
url = "http://localhost:8000/api/yield/predict"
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

print("Testing yield prediction API...")
print(f"URL: {url}")
print(f"Payload: {json.dumps(payload, indent=2)}")

try:
    response = requests.post(url, json=payload, timeout=10)
    print(f"\nStatus Code: {response.status_code}")
    print(f"Response: {response.text}")
    
    if response.status_code == 200:
        data = response.json()
        print(f"\nSuccess! Predicted yield: {data.get('predicted_yield_kg_per_ha')} kg/ha")
        print(f"Confidence interval: {data.get('confidence_interval')}")
except Exception as e:
    print(f"\nError: {e}")
    import traceback
    traceback.print_exc()