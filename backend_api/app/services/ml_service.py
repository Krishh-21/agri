"""
Machine Learning service for crop recommendation
"""
import numpy as np
import pickle
import os
from typing import Dict, List, Optional
from app.core.config import settings
from app.services.indian_crops import get_crop_info, format_currency


class CropRecommendationService:
    """Service for crop recommendation using ML models"""
    
    def __init__(self):
        self.model = None
        self.scaler = None
        self.label_encoder = None
        self.crop_labels = [
            "rice", "maize", "chickpea", "kidneybeans", "pigeonpeas",
            "mothbeans", "mungbean", "blackgram", "lentil", "pomegranate",
            "banana", "mango", "grapes", "watermelon", "muskmelon",
            "apple", "orange", "papaya", "coconut", "cotton", "jute", "coffee"
        ]
        self.load_model()
    
    def load_model(self):
        """Load the trained ML model"""
        model_path = settings.ML_MODEL_PATH
        # Try absolute path first, then relative
        if not os.path.isabs(model_path):
            # Go up from app/services/ to backend_api/, then to ml_models/
            base_dir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
            model_path = os.path.join(base_dir, model_path)
        
        if os.path.exists(model_path):
            try:
                with open(model_path, 'rb') as f:
                    model_data = pickle.load(f)
                    # Handle both old format (just model) and new format (dict with model, scaler, etc.)
                    if isinstance(model_data, dict):
                        self.model = model_data.get('model')
                        self.scaler = model_data.get('scaler')
                        self.label_encoder = model_data.get('label_encoder')
                        if model_data.get('crop_labels'):
                            self.crop_labels = model_data['crop_labels']
                        if model_data.get('feature_names'):
                            self.feature_names = model_data['feature_names']
                        print(f"✓ Loaded trained model from {model_path}")
                    else:
                        self.model = model_data
                        print(f"✓ Loaded model from {model_path}")
            except Exception as e:
                print(f"Error loading model: {e}")
                self.model = None
                self.scaler = None
                self.label_encoder = None
        else:
            print(f"Model file not found at {model_path}. Using rule-based fallback.")
            print("To train a model, run: python ml_models/train_crop_recommendation.py")
            self.model = None
            self.scaler = None
            self.label_encoder = None
    
    def predict_crop(
        self,
        nitrogen: float,
        phosphorus: float,
        potassium: float,
        temperature: float,
        humidity: float,
        ph: float,
        rainfall: float
    ) -> Dict:
        """
        Predict the best crop based on environmental conditions
        
        Args:
            nitrogen: Nitrogen content in soil
            phosphorus: Phosphorus content in soil
            potassium: Potassium content in soil
            temperature: Temperature in Celsius
            humidity: Humidity percentage
            ph: Soil pH level
            rainfall: Rainfall in mm
        
        Returns:
            Dictionary with crop recommendation and details
        """
        # Prepare input features
        # Model expects: nitrogen, phosphorus, potassium, temperature, humidity, ph, rainfall,
        #                organic_carbon, electrical_conductivity, farm_size, irrigation_available
        # For missing features, use default values
        organic_carbon = 1.0  # Default value if not provided
        electrical_conductivity = 0.5  # Default value
        farm_size = 10.0  # Default value
        irrigation_available = 1  # Default value
        
        # Base features
        base_features = np.array([[
            nitrogen, phosphorus, potassium, temperature,
            humidity, ph, rainfall, organic_carbon,
            electrical_conductivity, farm_size, irrigation_available
        ]])
        
        # Create DataFrame for feature engineering
        import pandas as pd
        df = pd.DataFrame({
            'nitrogen': [nitrogen],
            'phosphorus': [phosphorus],
            'potassium': [potassium],
            'temperature': [temperature],
            'humidity': [humidity],
            'ph': [ph],
            'rainfall': [rainfall],
            'organic_carbon': [organic_carbon],
            'electrical_conductivity': [electrical_conductivity],
            'farm_size': [farm_size],
            'irrigation_available': [irrigation_available]
        })
        
        # Add engineered features (same as training)
        df['np_ratio'] = df['nitrogen'] / (df['phosphorus'] + 1e-6)
        df['pk_ratio'] = df['phosphorus'] / (df['potassium'] + 1e-6)
        df['nk_ratio'] = df['nitrogen'] / (df['potassium'] + 1e-6)
        df['npk_sum'] = df['nitrogen'] + df['phosphorus'] + df['potassium']
        df['npk_balance'] = abs(df['nitrogen'] - df['phosphorus']) + abs(df['phosphorus'] - df['potassium'])
        
        df['temp_humidity_index'] = df['temperature'] * df['humidity'] / 100
        df['rainfall_temp_ratio'] = df['rainfall'] / (df['temperature'] + 1e-6)
        df['climate_score'] = (df['temperature'] / 30) * (df['humidity'] / 70) * (df['rainfall'] / 150)
        
        df['ph_category'] = pd.cut(df['ph'], bins=[0, 5.5, 6.5, 7.5, 14], labels=[0, 1, 2, 3])
        df['ph_category'] = df['ph_category'].astype(float).fillna(1.0)
        df['soil_fertility'] = (df['nitrogen'] + df['phosphorus'] + df['potassium']) / 300
        df['organic_matter_ratio'] = df['organic_carbon'] / (df['electrical_conductivity'] + 1e-6)
        
        df['season_kharif'] = ((df['temperature'] > 25) & (df['rainfall'] > 150)).astype(int)
        df['season_rabi'] = ((df['temperature'] >= 15) & (df['temperature'] <= 25) & (df['rainfall'] < 100)).astype(int)
        df['season_zaid'] = ((df['temperature'] > 30) & (df['rainfall'] < 50)).astype(int)
        
        df['rice_suitability'] = (
            (df['rainfall'] > 150).astype(int) * 0.3 +
            (df['humidity'] > 70).astype(int) * 0.3 +
            ((df['temperature'] >= 20) & (df['temperature'] <= 35)).astype(int) * 0.2 +
            ((df['ph'] >= 6.0) & (df['ph'] <= 7.0)).astype(int) * 0.2
        )
        
        df['wheat_suitability'] = (
            (df['rainfall'] < 100).astype(int) * 0.3 +
            ((df['temperature'] >= 10) & (df['temperature'] <= 25)).astype(int) * 0.3 +
            ((df['ph'] >= 6.0) & (df['ph'] <= 7.5)).astype(int) * 0.2 +
            (df['nitrogen'] > 80).astype(int) * 0.2
        )
        
        df['cotton_suitability'] = (
            (df['temperature'] > 25).astype(int) * 0.3 +
            ((df['rainfall'] >= 70) & (df['rainfall'] <= 150)).astype(int) * 0.3 +
            ((df['ph'] >= 6.0) & (df['ph'] <= 7.5)).astype(int) * 0.2 +
            (df['humidity'] >= 60).astype(int) * 0.2
        )
        
        df['maize_suitability'] = (
            ((df['temperature'] >= 20) & (df['temperature'] <= 30)).astype(int) * 0.3 +
            ((df['rainfall'] >= 70) & (df['rainfall'] <= 150)).astype(int) * 0.3 +
            ((df['ph'] >= 6.0) & (df['ph'] <= 7.0)).astype(int) * 0.2 +
            (df['nitrogen'] > 60).astype(int) * 0.2
        )
        
        df['chickpea_suitability'] = (
            (df['nitrogen'] < 50).astype(int) * 0.3 +
            ((df['temperature'] >= 15) & (df['temperature'] <= 25)).astype(int) * 0.3 +
            (df['rainfall'] < 80).astype(int) * 0.2 +
            (df['phosphorus'] > 40).astype(int) * 0.2
        )
        
        df['sugarcane_suitability'] = (
            (df['nitrogen'] > 100).astype(int) * 0.25 +
            (df['temperature'] > 25).astype(int) * 0.25 +
            (df['rainfall'] > 150).astype(int) * 0.25 +
            (df['humidity'] > 70).astype(int) * 0.25
        )
        
        # Get feature names from model if available, otherwise use all
        if hasattr(self, 'feature_names') and self.feature_names:
            # Use the same feature order as training
            feature_names = self.feature_names
            features = df[feature_names].values
        else:
            # Fallback: use all features in order
            features = df.values
        
        if self.model is not None:
            try:
                # Scale features if scaler is available
                if self.scaler is not None:
                    features = self.scaler.transform(features)
                
                # Use ML model for prediction
                prediction = self.model.predict(features)[0]
                probabilities = self.model.predict_proba(features)[0]
                confidence = float(max(probabilities))
                
                # Decode label if label_encoder is available
                if self.label_encoder is not None:
                    crop_name = self.label_encoder.inverse_transform([prediction])[0]
                else:
                    crop_name = self.crop_labels[prediction] if prediction < len(self.crop_labels) else "unknown"
            except Exception as e:
                print(f"Model prediction error: {e}")
                crop_name, confidence = self._rule_based_prediction(
                    nitrogen, phosphorus, potassium, temperature, humidity, ph, rainfall
                )
        else:
            # Fallback to rule-based prediction
            crop_name, confidence = self._rule_based_prediction(
                nitrogen, phosphorus, potassium, temperature, humidity, ph, rainfall
            )
        
        # Calculate expected yield and income (simplified estimates)
        expected_yield, expected_income = self._estimate_yield_and_income(
            crop_name, nitrogen, phosphorus, potassium, rainfall
        )
        
        # Get Indian crop information
        crop_info = get_crop_info(crop_name)
        
        return {
            "crop_name": crop_name,
            "crop_name_hindi": crop_info.get("hindi", crop_name),
            "confidence_score": confidence,
            "expected_yield": expected_yield,
            "expected_income": expected_income,
            "expected_income_formatted": format_currency(expected_income),
            "recommended_season": self._get_season(temperature, rainfall),
            "fertilizer_suggestion": self._suggest_fertilizer(nitrogen, phosphorus, potassium),
            "msp_2024": crop_info.get("msp_2024"),
            "major_states": crop_info.get("major_states", [])
        }
    
    def _rule_based_prediction(
        self,
        nitrogen: float,
        phosphorus: float,
        potassium: float,
        temperature: float,
        humidity: float,
        ph: float,
        rainfall: float
    ) -> tuple:
        """Rule-based crop recommendation as fallback"""
        # Simple rule-based logic
        if temperature > 30 and rainfall > 200:
            return "rice", 0.75
        elif temperature > 25 and ph > 6.5:
            return "maize", 0.70
        elif temperature > 20 and humidity > 60:
            return "cotton", 0.65
        elif ph > 7 and rainfall < 100:
            return "wheat", 0.70
        else:
            return "maize", 0.60
    
    def _estimate_yield_and_income(
        self,
        crop_name: str,
        nitrogen: float,
        phosphorus: float,
        potassium: float,
        rainfall: float
    ) -> tuple:
        """Estimate yield and income based on crop and conditions"""
        # Base yields per acre (in kg)
        base_yields = {
            "rice": 2500, "maize": 3000, "wheat": 2000, "cotton": 500,
            "sugarcane": 50000, "potato": 15000, "tomato": 20000
        }
        
        # Base prices per kg (in INR) - Based on Indian market prices (AGMARKNET)
        base_prices = {
            "rice": 25, "maize": 18, "wheat": 22, "cotton": 120,
            "sugarcane": 3, "potato": 15, "tomato": 30,
            "chickpea": 60, "kidneybeans": 80, "pigeonpeas": 65,
            "mothbeans": 70, "mungbean": 75, "blackgram": 70,
            "lentil": 85, "pomegranate": 60, "banana": 25,
            "mango": 40, "grapes": 80, "watermelon": 20,
            "muskmelon": 25, "apple": 100, "orange": 50,
            "papaya": 20, "coconut": 25, "jute": 45, "coffee": 200
        }
        
        # Get base values or use defaults
        base_yield = base_yields.get(crop_name.lower(), 2000)
        base_price = base_prices.get(crop_name.lower(), 0.5)
        
        # Adjust based on soil nutrients (simplified)
        nutrient_factor = (nitrogen + phosphorus + potassium) / 300
        rainfall_factor = min(rainfall / 200, 1.5)
        
        adjusted_yield = base_yield * (0.7 + 0.3 * nutrient_factor) * (0.8 + 0.2 * rainfall_factor)
        expected_income = adjusted_yield * base_price
        
        return round(adjusted_yield, 2), round(expected_income, 2)
    
    def _get_season(self, temperature: float, rainfall: float) -> str:
        """Determine recommended planting season (Indian seasons)"""
        if temperature > 25 and rainfall > 150:
            return "Kharif (Monsoon)"  # June-October
        elif temperature > 20 and rainfall < 100:
            return "Rabi (Winter)"  # October-March
        elif temperature > 25 and rainfall < 100:
            return "Zaid (Summer)"  # March-June
        else:
            return "Rabi (Winter)"
    
    def _suggest_fertilizer(self, nitrogen: float, phosphorus: float, potassium: float) -> Dict:
        """Suggest fertilizer based on nutrient levels"""
        suggestions = []
        
        if nitrogen < 50:
            suggestions.append("Add nitrogen-rich fertilizer (Urea - यूरिया)")
        if phosphorus < 30:
            suggestions.append("Add phosphorus-rich fertilizer (DAP - डीएपी)")
        if potassium < 40:
            suggestions.append("Add potassium-rich fertilizer (MOP/Potash - पोटाश)")
        
        if not suggestions:
            suggestions.append("Soil nutrients are adequate")
        
        return {
            "suggestions": suggestions,
            "nitrogen_level": "low" if nitrogen < 50 else "adequate",
            "phosphorus_level": "low" if phosphorus < 30 else "adequate",
            "potassium_level": "low" if potassium < 40 else "adequate"
        }


# Global instance
crop_service = CropRecommendationService()

