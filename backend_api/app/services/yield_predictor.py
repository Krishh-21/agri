"""
Yield prediction service for agricultural planning
"""
import numpy as np
from typing import Dict, Optional
from app.services.ml_service import crop_service
from app.services.indian_crops import get_crop_info

# Crop data with optimal parameters (based on ICAR/agricultural research)
CROP_DATA = {
    "rice": {
        "optimal_npk": {"n": [70, 120], "p": [30, 60], "k": [30, 60]},
        "optimal_temp": [22, 32],
        "optimal_humidity": [70, 90],
        "optimal_ph": [5.5, 7.0],
        "optimal_rainfall": [150, 300],
        "base_yield_kg_acre": 2500,
        "base_price_inr_kg": 30
    },
    "wheat": {
        "optimal_npk": {"n": [80, 150], "p": [40, 80], "k": [40, 80]},
        "optimal_temp": [10, 25],
        "optimal_humidity": [50, 70],
        "optimal_ph": [6.0, 7.5],
        "optimal_rainfall": [30, 100],
        "base_yield_kg_acre": 2000,
        "base_price_inr_kg": 25
    },
    "maize": {
        "optimal_npk": {"n": [80, 120], "p": [40, 60], "k": [40, 60]},
        "optimal_temp": [20, 30],
        "optimal_humidity": [60, 80],
        "optimal_ph": [6.0, 7.0],
        "optimal_rainfall": [70, 150],
        "base_yield_kg_acre": 3000,
        "base_price_inr_kg": 20
    },
    "cotton": {
        "optimal_npk": {"n": [60, 100], "p": [30, 50], "k": [30, 50]},
        "optimal_temp": [25, 35],
        "optimal_humidity": [60, 80],
        "optimal_ph": [6.0, 7.5],
        "optimal_rainfall": [70, 150],
        "base_yield_kg_acre": 500,
        "base_price_inr_kg": 150
    },
    "chickpea": {
        "optimal_npk": {"n": [20, 50], "p": [40, 60], "k": [20, 40]},
        "optimal_temp": [15, 25],
        "optimal_humidity": [40, 60],
        "optimal_ph": [6.0, 7.5],
        "optimal_rainfall": [30, 80],
        "base_yield_kg_acre": 1200,
        "base_price_inr_kg": 60
    },
    "sugarcane": {
        "optimal_npk": {"n": [120, 200], "p": [60, 100], "k": [60, 100]},
        "optimal_temp": [25, 35],
        "optimal_humidity": [70, 90],
        "optimal_ph": [6.0, 7.5],
        "optimal_rainfall": [150, 250],
        "base_yield_kg_acre": 50000,
        "base_price_inr_kg": 3
    },
    "potato": {
        "optimal_npk": {"n": [80, 120], "p": [60, 100], "k": [100, 150]},
        "optimal_temp": [15, 25],
        "optimal_humidity": [70, 80],
        "optimal_ph": [5.0, 6.5],
        "optimal_rainfall": [50, 100],
        "base_yield_kg_acre": 15000,
        "base_price_inr_kg": 15
    },
    "tomato": {
        "optimal_npk": {"n": [60, 100], "p": [40, 60], "k": [80, 120]},
        "optimal_temp": [20, 30],
        "optimal_humidity": [60, 80],
        "optimal_ph": [6.0, 7.0],
        "optimal_rainfall": [50, 100],
        "base_yield_kg_acre": 20000,
        "base_price_inr_kg": 25
    },
    "groundnut": {
        "optimal_npk": {"n": [20, 40], "p": [30, 50], "k": [20, 40]},
        "optimal_temp": [25, 30],
        "optimal_humidity": [60, 70],
        "optimal_ph": [6.0, 7.0],
        "optimal_rainfall": [50, 100],
        "base_yield_kg_acre": 1500,
        "base_price_inr_kg": 50
    },
    "soybean": {
        "optimal_npk": {"n": [20, 40], "p": [40, 60], "k": [30, 50]},
        "optimal_temp": [20, 30],
        "optimal_humidity": [60, 80],
        "optimal_ph": [6.0, 7.0],
        "optimal_rainfall": [70, 120],
        "base_yield_kg_acre": 1800,
        "base_price_inr_kg": 45
    }
}

def get_crop_data(crop_name):
    """Get crop data with optimal parameters"""
    crop_lower = crop_name.lower()
    return CROP_DATA.get(crop_lower, {
        "optimal_npk": {"n": [50, 100], "p": [25, 50], "k": [25, 50]},
        "optimal_temp": [15, 30],
        "optimal_humidity": [50, 80],
        "optimal_ph": [6.0, 7.0],
        "optimal_rainfall": [100, 200],
        "base_yield_kg_acre": 2000,
        "base_price_inr_kg": 25
    })


class YieldPredictor:
    """Service for predicting crop yields based on environmental conditions"""
    
    def predict_yield(
        self,
        crop_name: str,
        nitrogen: float,
        phosphorus: float,
        potassium: float,
        temperature: float,
        humidity: float,
        ph: float,
        rainfall: float,
        area: float = 1.0,
        organic_carbon: Optional[float] = None,
        electrical_conductivity: Optional[float] = None,
        irrigation_available: bool = True
    ) -> Dict:
        """
        Predict crop yield based on environmental conditions
        
        Args:
            crop_name: Name of the crop
            nitrogen: Nitrogen content in soil (kg/acre)
            phosphorus: Phosphorus content in soil (kg/acre)
            potassium: Potassium content in soil (kg/acre)
            temperature: Average temperature (°C)
            humidity: Average humidity (%)
            ph: Soil pH level
            rainfall: Total rainfall (mm)
            area: Field area in acres
            organic_carbon: Organic carbon content (%)
            electrical_conductivity: EC (dS/m)
            irrigation_available: Whether irrigation is available
        
        Returns:
            Dictionary with yield prediction and details
        """
        crop_name_lower = crop_name.lower()
        
        # Get crop-specific data
        crop_data = get_crop_data(crop_name_lower)
        
        # Base yield per acre (in kg)
        base_yield = crop_data.get("base_yield_kg_acre", 2000)
        
        # Calculate yield factors based on conditions
        factors = self._calculate_yield_factors(
            crop_name_lower,
            nitrogen, phosphorus, potassium,
            temperature, humidity, ph, rainfall,
            organic_carbon, electrical_conductivity, irrigation_available,
            crop_data
        )
        
        # Calculate predicted yield
        predicted_yield_per_acre = base_yield * factors['total_factor']
        total_yield = predicted_yield_per_acre * area
        
        # Calculate expected income
        base_price = crop_data.get("base_price_inr_kg", 25)
        expected_income = total_yield * base_price
        
        # Determine yield category
        yield_category = self._categorize_yield(
            predicted_yield_per_acre,
            base_yield,
            crop_data
        )
        
        # Get recommendations for improvement
        recommendations = self._get_yield_improvement_recommendations(
            crop_name_lower,
            nitrogen, phosphorus, potassium,
            temperature, humidity, ph, rainfall,
            crop_data,
            factors
        )
        
        return {
            "crop_name": crop_name,
            "predicted_yield_per_acre": round(predicted_yield_per_acre, 2),
            "total_yield": round(total_yield, 2),
            "area": area,
            "yield_category": yield_category,
            "expected_income": round(expected_income, 2),
            "base_yield": base_yield,
            "yield_factors": {
                "soil_fertility": round(factors['soil_factor'], 3),
                "climate": round(factors['climate_factor'], 3),
                "water": round(factors['water_factor'], 3),
                "overall": round(factors['total_factor'], 3)
            },
            "recommendations": recommendations,
            "confidence": self._calculate_confidence(factors)
        }
    
    def _calculate_yield_factors(
        self,
        crop_name: str,
        nitrogen: float,
        phosphorus: float,
        potassium: float,
        temperature: float,
        humidity: float,
        ph: float,
        rainfall: float,
        organic_carbon: Optional[float],
        electrical_conductivity: Optional[float],
        irrigation_available: bool,
        crop_data: Dict
    ) -> Dict:
        """Calculate yield adjustment factors"""
        
        # Get optimal ranges from crop data
        optimal_npk = crop_data.get("optimal_npk", {})
        optimal_temp = crop_data.get("optimal_temp", [15, 30])
        optimal_humidity = crop_data.get("optimal_humidity", [50, 80])
        optimal_ph = crop_data.get("optimal_ph", [6.0, 7.0])
        optimal_rainfall = crop_data.get("optimal_rainfall", [100, 200])
        
        # 1. Soil Fertility Factor (NPK)
        n_optimal = np.mean(optimal_npk.get("n", [50, 100]))
        p_optimal = np.mean(optimal_npk.get("p", [25, 50]))
        k_optimal = np.mean(optimal_npk.get("k", [25, 50]))
        
        n_factor = min(nitrogen / n_optimal, 1.2) if n_optimal > 0 else 1.0
        p_factor = min(phosphorus / p_optimal, 1.2) if p_optimal > 0 else 1.0
        k_factor = min(potassium / k_optimal, 1.2) if k_optimal > 0 else 1.0
        
        # Average NPK factor (weighted)
        npk_factor = (n_factor * 0.4 + p_factor * 0.3 + k_factor * 0.3)
        npk_factor = max(0.5, min(npk_factor, 1.2))  # Clamp between 0.5 and 1.2
        
        # Organic carbon factor
        if organic_carbon:
            oc_factor = min(organic_carbon / 1.0, 1.1)  # Optimal around 1%
        else:
            oc_factor = 1.0
        
        soil_factor = npk_factor * 0.8 + oc_factor * 0.2
        
        # 2. Climate Factor (Temperature, Humidity)
        temp_optimal = np.mean(optimal_temp)
        temp_range = optimal_temp[1] - optimal_temp[0]
        temp_deviation = abs(temperature - temp_optimal) / (temp_range / 2) if temp_range > 0 else 0
        temp_factor = max(0.6, 1.0 - temp_deviation * 0.3)
        
        humidity_optimal = np.mean(optimal_humidity)
        humidity_range = optimal_humidity[1] - optimal_humidity[0]
        humidity_deviation = abs(humidity - humidity_optimal) / (humidity_range / 2) if humidity_range > 0 else 0
        humidity_factor = max(0.7, 1.0 - humidity_deviation * 0.2)
        
        climate_factor = temp_factor * 0.6 + humidity_factor * 0.4
        
        # 3. Water Factor (Rainfall, Irrigation)
        rainfall_optimal = np.mean(optimal_rainfall)
        if rainfall < rainfall_optimal * 0.5:
            # Too little rainfall
            if irrigation_available:
                water_factor = 0.9  # Irrigation compensates
            else:
                water_factor = max(0.5, rainfall / (rainfall_optimal * 0.5))
        elif rainfall > rainfall_optimal * 1.5:
            # Too much rainfall
            water_factor = max(0.7, 1.0 - (rainfall - rainfall_optimal * 1.5) / rainfall_optimal)
        else:
            # Optimal rainfall
            water_factor = 1.0
        
        # pH factor
        ph_optimal = np.mean(optimal_ph)
        ph_range = optimal_ph[1] - optimal_ph[0]
        ph_deviation = abs(ph - ph_optimal) / (ph_range / 2) if ph_range > 0 else 0
        ph_factor = max(0.7, 1.0 - ph_deviation * 0.2)
        
        # Total factor (weighted combination)
        total_factor = (
            soil_factor * 0.35 +
            climate_factor * 0.25 +
            water_factor * 0.25 +
            ph_factor * 0.15
        )
        
        # Clamp total factor
        total_factor = max(0.4, min(total_factor, 1.3))
        
        return {
            "soil_factor": soil_factor,
            "climate_factor": climate_factor,
            "water_factor": water_factor,
            "ph_factor": ph_factor,
            "total_factor": total_factor
        }
    
    def _categorize_yield(
        self,
        predicted_yield: float,
        base_yield: float,
        crop_data: Dict
    ) -> str:
        """Categorize yield as low, medium, high, or excellent"""
        ratio = predicted_yield / base_yield if base_yield > 0 else 1.0
        
        if ratio >= 1.1:
            return "Excellent"
        elif ratio >= 0.9:
            return "High"
        elif ratio >= 0.7:
            return "Medium"
        else:
            return "Low"
    
    def _get_yield_improvement_recommendations(
        self,
        crop_name: str,
        nitrogen: float,
        phosphorus: float,
        potassium: float,
        temperature: float,
        humidity: float,
        ph: float,
        rainfall: float,
        crop_data: Dict,
        factors: Dict
    ) -> list:
        """Get recommendations to improve yield"""
        recommendations = []
        
        # Soil recommendations
        optimal_npk = crop_data.get("optimal_npk", {})
        n_optimal = np.mean(optimal_npk.get("n", [50, 100]))
        p_optimal = np.mean(optimal_npk.get("p", [25, 50]))
        k_optimal = np.mean(optimal_npk.get("k", [25, 50]))
        
        if nitrogen < n_optimal * 0.8:
            recommendations.append(f"Add nitrogen fertilizer (current: {nitrogen:.1f} kg/acre, optimal: {n_optimal:.1f} kg/acre)")
        if phosphorus < p_optimal * 0.8:
            recommendations.append(f"Add phosphorus fertilizer (current: {phosphorus:.1f} kg/acre, optimal: {p_optimal:.1f} kg/acre)")
        if potassium < k_optimal * 0.8:
            recommendations.append(f"Add potassium fertilizer (current: {potassium:.1f} kg/acre, optimal: {k_optimal:.1f} kg/acre)")
        
        # Climate recommendations
        optimal_temp = crop_data.get("optimal_temp", [15, 30])
        if temperature < optimal_temp[0]:
            recommendations.append(f"Temperature is low ({temperature}°C). Consider planting in warmer season or use greenhouse.")
        elif temperature > optimal_temp[1]:
            recommendations.append(f"Temperature is high ({temperature}°C). Consider shade or irrigation to cool soil.")
        
        # Water recommendations
        optimal_rainfall = crop_data.get("optimal_rainfall", [100, 200])
        if rainfall < optimal_rainfall[0] * 0.7:
            recommendations.append(f"Rainfall is low ({rainfall}mm). Ensure adequate irrigation.")
        elif rainfall > optimal_rainfall[1] * 1.3:
            recommendations.append(f"Rainfall is high ({rainfall}mm). Ensure proper drainage.")
        
        # pH recommendations
        optimal_ph = crop_data.get("optimal_ph", [6.0, 7.0])
        if ph < optimal_ph[0]:
            recommendations.append(f"Soil pH is acidic ({ph:.1f}). Consider adding lime to raise pH.")
        elif ph > optimal_ph[1]:
            recommendations.append(f"Soil pH is alkaline ({ph:.1f}). Consider adding sulfur to lower pH.")
        
        if not recommendations:
            recommendations.append("Conditions are optimal for this crop. Maintain current practices.")
        
        return recommendations
    
    def _calculate_confidence(self, factors: Dict) -> float:
        """Calculate confidence in yield prediction"""
        # Higher confidence when factors are closer to optimal (1.0)
        factor_variance = abs(factors['total_factor'] - 1.0)
        confidence = max(0.6, 1.0 - factor_variance * 0.5)
        return round(confidence, 3)


yield_predictor = YieldPredictor()

