#!/usr/bin/env python3
"""Test yield prediction with detailed logging"""

import requests
import json
import time
import subprocess
import sys
import os

def start_server():
    """Start the FastAPI server in a subprocess"""
    cmd = [sys.executable, "-m", "uvicorn", "backend.api.main:app", "--reload", "--host", "0.0.0.0", "--port", "8000"]
    proc = subprocess.Popen(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        bufsize=1,
        universal_newlines=True
    )
    
    # Wait for server to start
    time.sleep(3)
    return proc

def test_yield_prediction():
    """Test the yield prediction API endpoint"""
    base_url = "http://localhost:8000"
    
    # First, check if server is running
    try:
        health_response = requests.get(f"{base_url}/api/health", timeout=5)
        print(f"Health check status: {health_response.status_code}")
        if health_response.status_code != 200:
            print("Server not running.")
            return False
    except requests.exceptions.ConnectionError:
        print("Server not running.")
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
        print(f"\nSending request to {base_url}/api/yield/predict")
        print(f"Payload: {json.dumps(payload, indent=2)}")
        
        response = requests.post(
            f"{base_url}/api/yield/predict",
            json=payload,
            timeout=10
        )
        
        print(f"\nResponse status: {response.status_code}")
        print(f"Response headers: {dict(response.headers)}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"\nSuccess! Response: {json.dumps(data, indent=2)}")
            return True
        else:
            print(f"\nError response: {response.text}")
            # Try to get more details
            try:
                error_data = response.json()
                print(f"Error details: {error_data}")
            except:
                pass
            return False
            
    except requests.exceptions.ConnectionError as e:
        print(f"Connection error: {e}")
        return False
    except requests.exceptions.Timeout as e:
        print(f"Timeout error: {e}")
        return False
    except Exception as e:
        print(f"Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("Testing Yield Prediction API Endpoint with Detailed Logging")
    print("=" * 60)
    
    # Check if server is already running
    server_proc = None
    try:
        health_response = requests.get("http://localhost:8000/api/health", timeout=2)
        if health_response.status_code == 200:
            print("Server is already running.")
        else:
            print("Server returned non-200 status, starting new server...")
            server_proc = start_server()
            time.sleep(5)
    except:
        print("Server not running, starting new server...")
        server_proc = start_server()
        time.sleep(5)
    
    success = test_yield_prediction()
    
    if server_proc:
        print("\nStopping server...")
        server_proc.terminate()
        server_proc.wait()
    
    if success:
        print("\n[OK] Yield prediction API endpoint is working correctly!")
    else:
        print("\n[FAIL] Yield prediction API endpoint test failed.")