"""
Test the improved model accuracy on real-world scenarios
"""
import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from app.services.ml_service import CropRecommendationService

def test_improved_model():
    """Test improved model with real-world data"""
    print("=" * 70)
    print("TESTING IMPROVED MODEL ON REAL-WORLD SCENARIOS")
    print("=" * 70)
    
    service = CropRecommendationService()
    
    if service.model is None:
        print("❌ Model not loaded. Please train the improved model first:")
        print("   python ml_models/improve_model_accuracy.py")
        return
    
    print("✅ Model loaded successfully\n")
    
    # Real-world test scenarios
    test_scenarios = [
        # Rice - Kharif
        {"name": "West Bengal Rice", "data": {
            "nitrogen": 80, "phosphorus": 40, "potassium": 40,
            "temperature": 28, "humidity": 75, "ph": 6.5, "rainfall": 200
        }, "expected": "rice"},
        {"name": "Tamil Nadu Rice", "data": {
            "nitrogen": 85, "phosphorus": 42, "potassium": 42,
            "temperature": 30, "humidity": 80, "ph": 6.2, "rainfall": 250
        }, "expected": "rice"},
        
        # Wheat - Rabi
        {"name": "Punjab Wheat", "data": {
            "nitrogen": 120, "phosphorus": 60, "potassium": 60,
            "temperature": 18, "humidity": 55, "ph": 7.5, "rainfall": 60
        }, "expected": "wheat"},
        {"name": "UP Wheat", "data": {
            "nitrogen": 100, "phosphorus": 50, "potassium": 50,
            "temperature": 20, "humidity": 60, "ph": 7.0, "rainfall": 80
        }, "expected": "wheat"},
        
        # Cotton - Kharif
        {"name": "Gujarat Cotton", "data": {
            "nitrogen": 70, "phosphorus": 35, "potassium": 35,
            "temperature": 30, "humidity": 65, "ph": 7.2, "rainfall": 120
        }, "expected": "cotton"},
        {"name": "Maharashtra Cotton", "data": {
            "nitrogen": 75, "phosphorus": 38, "potassium": 38,
            "temperature": 32, "humidity": 62, "ph": 7.8, "rainfall": 100
        }, "expected": "cotton"},
        
        # Maize
        {"name": "Karnataka Maize", "data": {
            "nitrogen": 90, "phosphorus": 45, "potassium": 45,
            "temperature": 25, "humidity": 70, "ph": 6.8, "rainfall": 100
        }, "expected": "maize"},
        {"name": "Bihar Maize", "data": {
            "nitrogen": 95, "phosphorus": 48, "potassium": 48,
            "temperature": 22, "humidity": 68, "ph": 7.0, "rainfall": 90
        }, "expected": "maize"},
        
        # Chickpea - Rabi
        {"name": "MP Chickpea", "data": {
            "nitrogen": 30, "phosphorus": 50, "potassium": 30,
            "temperature": 20, "humidity": 50, "ph": 7.0, "rainfall": 50
        }, "expected": "chickpea"},
        {"name": "Gujarat Chickpea", "data": {
            "nitrogen": 25, "phosphorus": 45, "potassium": 25,
            "temperature": 18, "humidity": 48, "ph": 7.2, "rainfall": 40
        }, "expected": "chickpea"},
        
        # Sugarcane
        {"name": "UP Sugarcane", "data": {
            "nitrogen": 150, "phosphorus": 75, "potassium": 75,
            "temperature": 28, "humidity": 75, "ph": 6.8, "rainfall": 180
        }, "expected": "sugarcane"},
        {"name": "Tamil Nadu Sugarcane", "data": {
            "nitrogen": 140, "phosphorus": 70, "potassium": 70,
            "temperature": 30, "humidity": 78, "ph": 7.0, "rainfall": 200
        }, "expected": "sugarcane"},
    ]
    
    print(f"Testing {len(test_scenarios)} real-world scenarios...\n")
    
    correct = 0
    results = []
    
    for i, scenario in enumerate(test_scenarios, 1):
        expected = scenario["expected"].lower()
        
        try:
            result = service.predict_crop(**scenario["data"])
            predicted = result.get("crop_name", "").lower()
            confidence = result.get("confidence_score", 0)
            
            is_correct = predicted == expected
            if is_correct:
                correct += 1
            
            status = "✅" if is_correct else "❌"
            print(f"{status} {i:2d}. {scenario['name']:25} | "
                  f"Expected: {expected:12} | Got: {predicted:12} | "
                  f"Confidence: {confidence:.1%}")
            
            results.append({
                "scenario": scenario["name"],
                "expected": expected,
                "predicted": predicted,
                "confidence": confidence,
                "correct": is_correct
            })
            
        except Exception as e:
            print(f"❌ {i:2d}. {scenario['name']:25} | Error: {e}")
            results.append({
                "scenario": scenario["name"],
                "expected": expected,
                "predicted": "ERROR",
                "confidence": 0,
                "correct": False
            })
    
    accuracy = (correct / len(test_scenarios)) * 100
    
    print("\n" + "=" * 70)
    print("RESULTS")
    print("=" * 70)
    print(f"Total Tests: {len(test_scenarios)}")
    print(f"Correct: {correct}")
    print(f"Incorrect: {len(test_scenarios) - correct}")
    print(f"Accuracy: {accuracy:.2f}%")
    print("=" * 70)
    
    # Breakdown by crop
    print("\nBreakdown by Crop:")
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
    if accuracy >= 80:
        print("✅ EXCELLENT! Model accuracy is good for production use.")
    elif accuracy >= 60:
        print("⚠️  GOOD! Model accuracy is acceptable but can be improved.")
    else:
        print("❌ NEEDS IMPROVEMENT! Consider retraining with more real data.")
    print("=" * 70)

if __name__ == "__main__":
    test_improved_model()



