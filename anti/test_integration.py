"""
Integration test for Agricultural Income AI Decision Support System
Tests all ML models and API endpoints
"""

import sys
import os
import json
import requests
import time
import subprocess
from typing import Dict, Any

# Add project root to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import ML models for direct testing
from backend.models.crop_recommendation import CropRecommendationModel
from backend.models.yield_prediction import YieldPredictionModel
from backend.models.price_forecasting import PriceForecastingModel
from backend.models.risk_assessment import RiskAssessmentModel, NSGAIIOptimizer

# API configuration
API_BASE_URL = "http://localhost:8000"
API_TIMEOUT = 30

def test_ml_models_directly():
    """Test ML models directly (without API)"""
    print("=" * 60)
    print("Testing ML Models Directly")
    print("=" * 60)
    
    results = {}
    
    # Test Crop Recommendation Model
    print("\n1. Testing Crop Recommendation Model...")
    try:
        crop_model = CropRecommendationModel()
        crop_model.load_model()
        
        # Test prediction
        test_features = [90, 42, 43, 20.8, 82.0, 6.5, 202.9]
        prediction = crop_model.predict([test_features])
        probabilities = crop_model.predict_proba([test_features])
        
        print(f"   Prediction: {prediction[0]}")
        print(f"   Probabilities shape: {probabilities.shape}")
        print(f"   [OK] Crop recommendation model working")
        results['crop_recommendation'] = 'PASS'
    except Exception as e:
        print(f"   [FAIL] Crop recommendation model failed: {e}")
        results['crop_recommendation'] = 'FAIL'
    
    # Test Yield Prediction Model
    print("\n2. Testing Yield Prediction Model...")
    try:
        yield_model = YieldPredictionModel()
        yield_model.load_model()
        
        # Test prediction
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
        print(f"   [OK] Yield prediction model working")
        results['yield_prediction'] = 'PASS'
    except Exception as e:
        print(f"   [FAIL] Yield prediction model failed: {e}")
        results['yield_prediction'] = 'FAIL'
    
    # Test Price Forecasting Model
    print("\n3. Testing Price Forecasting Model...")
    try:
        price_model = PriceForecastingModel()
        price_model.load_model()
        
        # Test forecast
        forecast = price_model.forecast('rice', 30)
        
        print(f"   Forecast keys: {list(forecast.keys())}")
        print(f"   Current price: {forecast.get('current_price', 'N/A')}")
        print(f"   [OK] Price forecasting model working")
        results['price_forecasting'] = 'PASS'
    except Exception as e:
        print(f"   [FAIL] Price forecasting model failed: {e}")
        results['price_forecasting'] = 'FAIL'
    
    # Test Risk Assessment Model
    print("\n4. Testing Risk Assessment Model...")
    try:
        risk_model = RiskAssessmentModel()
        
        # Test risk assessment
        test_input = {
            'crop_type': 'rice',
            'temperature': 28.5,
            'rainfall': 120.0,
            'humidity': 75.0,
            'soil_ph': 6.8,
            'organic_carbon': 0.9,
            'price_volatility': 0.3,
            'demand_supply_ratio': 1.2,
            'export_dependency': 0.2,
            'storage_capacity': 70.0,
            'historical_infestation': 0.1,
            'npk_levels': {'N': 300, 'P': 45, 'K': 220},
            'erosion_rate': 3.0,
            'irrigation_availability': 80.0,
            'crop_water_requirement': 110.0,
            'groundwater_level': 6.0,
            'extreme_events': {'drought': 0.1, 'flood': 0.05}
        }
        
        risk_result = risk_model.assess_composite_risk(test_input)
        
        print(f"   Composite risk score: {risk_result['composite_risk_score']:.3f}")
        print(f"   Risk level: {risk_result['risk_level']}")
        print(f"   [OK] Risk assessment model working")
        results['risk_assessment'] = 'PASS'
    except Exception as e:
        print(f"   [FAIL] Risk assessment model failed: {e}")
        results['risk_assessment'] = 'FAIL'
    
    # Test NSGA-II Optimizer
    print("\n5. Testing NSGA-II Optimizer...")
    try:
        optimizer = NSGAIIOptimizer()
        
        # Test optimization
        crops = ['rice', 'wheat', 'maize', 'cotton']
        constraints = {
            'max_total_area': 10.0,
            'min_diversity': 2,
            'max_risk_tolerance': 0.6
        }
        
        result = optimizer.optimize_portfolio(crops, constraints)
        
        print(f"   Optimization method: {result['optimization_method']}")
        print(f"   Expected income: Rs.{result['expected_income']:,.2f}")
        print(f"   Risk score: {result['risk_score']:.3f}")
        print(f"   [OK] NSGA-II optimizer working")
        results['nsga2_optimizer'] = 'PASS'
    except Exception as e:
        print(f"   [FAIL] NSGA-II optimizer failed: {e}")
        results['nsga2_optimizer'] = 'FAIL'
    
    return results

def test_api_endpoints():
    """Test API endpoints"""
    print("\n" + "=" * 60)
    print("Testing API Endpoints")
    print("=" * 60)
    
    results = {}
    
    # Test health endpoint
    print("\n1. Testing Health Endpoint...")
    try:
        response = requests.get(f"{API_BASE_URL}/api/health", timeout=API_TIMEOUT)
        if response.status_code == 200:
            print(f"   Status: {response.json().get('status', 'unknown')}")
            print(f"   [OK] Health endpoint working")
            results['health_endpoint'] = 'PASS'
        else:
            print(f"   [FAIL] Health endpoint failed with status {response.status_code}")
            results['health_endpoint'] = 'FAIL'
    except Exception as e:
        print(f"   [FAIL] Health endpoint failed: {e}")
        results['health_endpoint'] = 'FAIL'
    
    # Test crop recommendation endpoint
    print("\n2. Testing Crop Recommendation Endpoint...")
    try:
        payload = {
            "nitrogen": 90,
            "phosphorus": 42,
            "potassium": 43,
            "temperature": 20.8,
            "humidity": 82.0,
            "ph": 6.5,
            "rainfall": 202.9
        }
        response = requests.post(
            f"{API_BASE_URL}/api/crop/recommend",
            json=payload,
            timeout=API_TIMEOUT
        )
        if response.status_code == 200:
            data = response.json()
            print(f"   Recommended crop: {data.get('recommended_crop', 'N/A')}")
            print(f"   [OK] Crop recommendation endpoint working")
            results['crop_recommendation_api'] = 'PASS'
        else:
            print(f"   [FAIL] Crop recommendation endpoint failed with status {response.status_code}")
            print(f"   Response: {response.text}")
            results['crop_recommendation_api'] = 'FAIL'
    except Exception as e:
        print(f"   [FAIL] Crop recommendation endpoint failed: {e}")
        results['crop_recommendation_api'] = 'FAIL'
    
    # Test yield prediction endpoint
    print("\n3. Testing Yield Prediction Endpoint...")
    try:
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
        response = requests.post(
            f"{API_BASE_URL}/api/yield/predict",
            json=payload,
            timeout=API_TIMEOUT
        )
        if response.status_code == 200:
            data = response.json()
            print(f"   Predicted yield: {data.get('predicted_yield_kg_per_ha', 'N/A')} kg/ha")
            print(f"   [OK] Yield prediction endpoint working")
            results['yield_prediction_api'] = 'PASS'
        else:
            print(f"   [FAIL] Yield prediction endpoint failed with status {response.status_code}")
            results['yield_prediction_api'] = 'FAIL'
    except Exception as e:
        print(f"   [FAIL] Yield prediction endpoint failed: {e}")
        results['yield_prediction_api'] = 'FAIL'
    
    # Test risk assessment endpoint
    print("\n4. Testing Risk Assessment Endpoint...")
    try:
        payload = {
            "crop_type": "rice",
            "temperature": 28.5,
            "rainfall": 120.0,
            "humidity": 75.0,
            "soil_ph": 6.8,
            "organic_carbon": 0.9,
            "price_volatility": 0.3,
            "demand_supply_ratio": 1.2,
            "export_dependency": 0.2,
            "storage_capacity": 70.0,
            "historical_infestation": 0.1,
            "npk_levels": {"N": 300, "P": 45, "K": 220},
            "erosion_rate": 3.0,
            "irrigation_availability": 80.0,
            "crop_water_requirement": 110.0,
            "groundwater_level": 6.0,
            "extreme_events": {}
        }
        response = requests.post(
            f"{API_BASE_URL}/api/risk/assess",
            json=payload,
            timeout=API_TIMEOUT
        )
        if response.status_code == 200:
            data = response.json()
            print(f"   Risk score: {data.get('composite_risk_score', 'N/A')}")
            print(f"   Risk level: {data.get('risk_level', 'N/A')}")
            print(f"   [OK] Risk assessment endpoint working")
            results['risk_assessment_api'] = 'PASS'
        else:
            print(f"   [FAIL] Risk assessment endpoint failed with status {response.status_code}")
            results['risk_assessment_api'] = 'FAIL'
    except Exception as e:
        print(f"   [FAIL] Risk assessment endpoint failed: {e}")
        results['risk_assessment_api'] = 'FAIL'
    
    # Test portfolio optimization endpoint
    print("\n5. Testing Portfolio Optimization Endpoint...")
    try:
        payload = {
            "crops": ["rice", "wheat", "maize", "cotton"],
            "max_total_area": 10.0,
            "min_diversity": 2,
            "max_risk_tolerance": 0.6
        }
        response = requests.post(
            f"{API_BASE_URL}/api/portfolio/optimize",
            json=payload,
            timeout=API_TIMEOUT
        )
        if response.status_code == 200:
            data = response.json()
            print(f"   Optimization method: {data.get('optimization_method', 'N/A')}")
            print(f"   Expected income: Rs.{data.get('expected_income', 0):,.2f}")
            print(f"   [OK] Portfolio optimization endpoint working")
            results['portfolio_optimization_api'] = 'PASS'
        else:
            print(f"   [FAIL] Portfolio optimization endpoint failed with status {response.status_code}")
            results['portfolio_optimization_api'] = 'FAIL'
    except Exception as e:
        print(f"   [FAIL] Portfolio optimization endpoint failed: {e}")
        results['portfolio_optimization_api'] = 'FAIL'
    
    return results

def start_api_server():
    """Start the FastAPI server for testing"""
    print("\n" + "=" * 60)
    print("Starting API Server for Testing")
    print("=" * 60)
    
    # Check if server is already running
    try:
        response = requests.get(f"{API_BASE_URL}/api/health", timeout=5)
        if response.status_code == 200:
            print("API server is already running")
            return None
    except:
        pass
    
    # Start server in background
    print("Starting API server...")
    import subprocess
    import threading
    
    def run_server():
        subprocess.run([
            sys.executable, "-m", "uvicorn", 
            "backend.api.main:app",
            "--host", "0.0.0.0",
            "--port", "8000",
            "--reload"
        ])
    
    server_thread = threading.Thread(target=run_server, daemon=True)
    server_thread.start()
    
    # Wait for server to start
    print("Waiting for server to start...")
    for i in range(30):  # Wait up to 30 seconds
        try:
            response = requests.get(f"{API_BASE_URL}/api/health", timeout=5)
            if response.status_code == 200:
                print("API server started successfully")
                return server_thread
        except:
            pass
        time.sleep(1)
    
    print("Warning: Could not verify API server started")
    return server_thread

def main():
    """Main test function"""
    print("Agricultural Income AI Decision Support System - Integration Test")
    print("=" * 60)
    
    all_results = {}
    
    # Test ML models directly
    ml_results = test_ml_models_directly()
    all_results.update(ml_results)
    
    # Start API server and test endpoints
    server_thread = start_api_server()
    
    if server_thread or True:  # Even if server didn't start, try testing
        api_results = test_api_endpoints()
        all_results.update(api_results)
    
    # Print summary
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    
    passed = sum(1 for result in all_results.values() if result == 'PASS')
    total = len(all_results)
    
    print(f"\nTotal Tests: {total}")
    print(f"Passed: {passed}")
    print(f"Failed: {total - passed}")
    
    print("\nDetailed Results:")
    for test_name, result in all_results.items():
        status = "[OK] PASS" if result == 'PASS' else "[FAIL] FAIL"
        print(f"  {test_name:30} {status}")
    
    # Save results to file
    with open('test_results.json', 'w') as f:
        json.dump({
            'timestamp': time.strftime('%Y-%m-%d %H:%M:%S'),
            'results': all_results,
            'summary': {
                'total': total,
                'passed': passed,
                'failed': total - passed
            }
        }, f, indent=2)
    
    print(f"\nResults saved to test_results.json")
    
    if passed == total:
        print("\n[SUCCESS] All tests passed! System is ready for deployment.")
        return 0
    else:
        print(f"\n[WARNING] {total - passed} test(s) failed. Review the errors above.")
        return 1

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)