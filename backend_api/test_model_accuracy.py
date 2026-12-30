"""
Test ML model with real-world data and check accuracy
"""
import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from app.services.ml_service import CropRecommendationService
import pandas as pd

def create_real_world_test_data():
    """Create test data based on real-world Indian agricultural conditions"""
    # Real-world data based on ICAR, IMD, and agricultural extension data
    test_data = [
        # Rice - Kharif season
        {"nitrogen": 80, "phosphorus": 40, "potassium": 40, "temperature": 28, "humidity": 75, "ph": 6.5, "rainfall": 200, "expected": "rice"},
        {"nitrogen": 85, "phosphorus": 42, "potassium": 42, "temperature": 30, "humidity": 80, "ph": 6.2, "rainfall": 250, "expected": "rice"},
        
        # Wheat - Rabi season
        {"nitrogen": 120, "phosphorus": 60, "potassium": 60, "temperature": 18, "humidity": 55, "ph": 7.5, "rainfall": 60, "expected": "wheat"},
        {"nitrogen": 100, "phosphorus": 50, "potassium": 50, "temperature": 20, "humidity": 60, "ph": 7.0, "rainfall": 80, "expected": "wheat"},
        
        # Cotton - Kharif
        {"nitrogen": 70, "phosphorus": 35, "potassium": 35, "temperature": 30, "humidity": 65, "ph": 7.2, "rainfall": 120, "expected": "cotton"},
        {"nitrogen": 75, "phosphorus": 38, "potassium": 38, "temperature": 32, "humidity": 62, "ph": 7.8, "rainfall": 100, "expected": "cotton"},
        
        # Maize
        {"nitrogen": 90, "phosphorus": 45, "potassium": 45, "temperature": 25, "humidity": 70, "ph": 6.8, "rainfall": 100, "expected": "maize"},
        {"nitrogen": 95, "phosphorus": 48, "potassium": 48, "temperature": 22, "humidity": 68, "ph": 7.0, "rainfall": 90, "expected": "maize"},
        
        # Chickpea - Rabi
        {"nitrogen": 30, "phosphorus": 50, "potassium": 30, "temperature": 20, "humidity": 50, "ph": 7.0, "rainfall": 50, "expected": "chickpea"},
        {"nitrogen": 25, "phosphorus": 45, "potassium": 25, "temperature": 18, "humidity": 48, "ph": 7.2, "rainfall": 40, "expected": "chickpea"},
        
        # Sugarcane
        {"nitrogen": 150, "phosphorus": 75, "potassium": 75, "temperature": 28, "humidity": 75, "ph": 6.8, "rainfall": 180, "expected": "sugarcane"},
        {"nitrogen": 140, "phosphorus": 70, "potassium": 70, "temperature": 30, "humidity": 78, "ph": 7.0, "rainfall": 200, "expected": "sugarcane"},
        
        # Groundnut
        {"nitrogen": 25, "phosphorus": 40, "potassium": 25, "temperature": 28, "humidity": 65, "ph": 6.5, "rainfall": 80, "expected": "groundnut"},
        
        # Soybean
        {"nitrogen": 35, "phosphorus": 55, "potassium": 40, "temperature": 26, "humidity": 68, "ph": 6.5, "rainfall": 110, "expected": "soybean"},
    ]
    return test_data

def test_model():
    """Test model accuracy"""
    print("=" * 70)
    print("ML MODEL ACCURACY TEST WITH REAL-WORLD DATA")
    print("=" * 70)
    
    # Initialize service
    print("\n1. Loading ML Model...")
    service = CropRecommendationService()
    
    if service.model is None:
        print("❌ ERROR: Model not loaded!")
        print("   Model file not found. Using rule-based fallback.")
        print("   To train model: python ml_models/train_crop_recommendation.py")
        return
    
    print("✅ Model loaded successfully")
    print(f"   Model type: {type(service.model).__name__}")
    print(f"   Supported crops: {len(service.crop_labels)}")
    
    # Get test data
    print("\n2. Loading test data...")
    test_data = create_real_world_test_data()
    print(f"✅ Loaded {len(test_data)} real-world test scenarios")
    
    # Test predictions
    print("\n3. Testing predictions...")
    print("-" * 70)
    
    correct = 0
    total = len(test_data)
    results = []
    
    for i, test in enumerate(test_data, 1):
        expected = test.pop("expected").lower()
        
        try:
            result = service.predict_crop(**test)
            predicted = result.get("crop_name", "").lower()
            confidence = result.get("confidence_score", 0)
            
            is_correct = predicted == expected
            if is_correct:
                correct += 1
            
            status = "✅" if is_correct else "❌"
            print(f"{status} Test {i:2d}: Expected {expected:12} | Got {predicted:12} | Confidence: {confidence:.1%}")
            
            results.append({
                "test": i,
                "expected": expected,
                "predicted": predicted,
                "confidence": confidence,
                "correct": is_correct
            })
            
        except Exception as e:
            print(f"❌ Test {i:2d}: Error - {e}")
            results.append({
                "test": i,
                "expected": expected,
                "predicted": "ERROR",
                "confidence": 0,
                "correct": False
            })
    
    # Calculate accuracy
    accuracy = (correct / total) * 100
    
    print("-" * 70)
    print("\n4. RESULTS:")
    print("=" * 70)
    print(f"Total Tests: {total}")
    print(f"Correct Predictions: {correct}")
    print(f"Incorrect Predictions: {total - correct}")
    print(f"Accuracy: {accuracy:.2f}%")
    print("=" * 70)
    
    # Breakdown by crop
    print("\n5. Breakdown by Crop:")
    print("-" * 70)
    crop_stats = {}
    for result in results:
        crop = result["expected"]
        if crop not in crop_stats:
            crop_stats[crop] = {"total": 0, "correct": 0}
        crop_stats[crop]["total"] += 1
        if result["correct"]:
            crop_stats[crop]["correct"] += 1
    
    for crop, stats in sorted(crop_stats.items()):
        crop_accuracy = (stats["correct"] / stats["total"]) * 100
        print(f"  {crop:15} : {stats['correct']}/{stats['total']} = {crop_accuracy:.1f}%")
    
    print("\n" + "=" * 70)
    print("✅ Testing Complete!")
    print("=" * 70)
    
    return accuracy

if __name__ == "__main__":
    test_model()



