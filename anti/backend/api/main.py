"""
Main FastAPI application for Agricultural Income AI Decision Support System
Provides REST API endpoints for all ML engines and data services
"""

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from typing import Dict, List, Optional, Any
import uvicorn
import sys
import os

# Add parent directory to path to import models
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from backend.models.crop_recommendation import CropRecommendationModel
from backend.models.yield_prediction import YieldPredictionModel
from backend.models.price_forecasting import PriceForecastingModel
from backend.models.risk_assessment import RiskAssessmentModel, NSGAIIOptimizer

# Initialize FastAPI app
app = FastAPI(
    title="Agricultural Income AI Decision Support System",
    description="AI-driven decision support system for agricultural income optimization with crop recommendation, yield prediction, price forecasting, and risk assessment",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, restrict to specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize ML models (lazy loading)
crop_model = None
yield_model = None
price_model = None
risk_model = None
optimizer = None

def get_crop_model():
    """Get or initialize crop recommendation model"""
    global crop_model
    if crop_model is None:
        try:
            crop_model = CropRecommendationModel()
            crop_model.load_model()
        except Exception as e:
            print(f"Error loading crop model: {e}")
            crop_model = CropRecommendationModel()  # Use default
    return crop_model

def get_yield_model():
    """Get or initialize yield prediction model"""
    global yield_model
    if yield_model is None:
        try:
            yield_model = YieldPredictionModel()
            yield_model.load_model()
        except Exception as e:
            print(f"Error loading yield model: {e}")
            yield_model = YieldPredictionModel()  # Use default
    return yield_model

def get_price_model():
    """Get or initialize price forecasting model"""
    global price_model
    if price_model is None:
        try:
            price_model = PriceForecastingModel()
            price_model.load_model()
        except Exception as e:
            print(f"Error loading price model: {e}")
            price_model = PriceForecastingModel()  # Use default
    return price_model

def get_risk_model():
    """Get or initialize risk assessment model"""
    global risk_model
    if risk_model is None:
        risk_model = RiskAssessmentModel()
    return risk_model

def get_optimizer():
    """Get or initialize NSGA-II optimizer"""
    global optimizer
    if optimizer is None:
        optimizer = NSGAIIOptimizer()
    return optimizer

# Pydantic models for request/response validation
class CropRecommendationRequest(BaseModel):
    nitrogen: float = Field(..., ge=0, le=200, description="Nitrogen content in soil (kg/ha)")
    phosphorus: float = Field(..., ge=0, le=200, description="Phosphorus content in soil (kg/ha)")
    potassium: float = Field(..., ge=0, le=200, description="Potassium content in soil (kg/ha)")
    temperature: float = Field(..., ge=0, le=50, description="Temperature in Celsius")
    humidity: float = Field(..., ge=0, le=100, description="Relative humidity (%)")
    ph: float = Field(..., ge=3, le=10, description="Soil pH")
    rainfall: float = Field(..., ge=0, le=500, description="Rainfall in mm")

class YieldPredictionRequest(BaseModel):
    crop_type: str = Field(..., description="Type of crop (rice, wheat, maize, etc.)")
    nitrogen: float = Field(..., ge=0, le=300, description="Nitrogen fertilizer (kg/ha)")
    phosphorus: float = Field(..., ge=0, le=100, description="Phosphorus fertilizer (kg/ha)")
    potassium: float = Field(..., ge=0, le=200, description="Potassium fertilizer (kg/ha)")
    temperature: float = Field(..., ge=0, le=50, description="Average temperature (°C)")
    rainfall: float = Field(..., ge=0, le=500, description="Rainfall (mm)")
    soil_ph: float = Field(..., ge=3, le=10, description="Soil pH")
    organic_carbon: float = Field(..., ge=0, le=2, description="Organic carbon (%)")
    ndvi: Optional[float] = Field(0.5, ge=0, le=1, description="Normalized Difference Vegetation Index")
    evi: Optional[float] = Field(0.5, ge=0, le=1, description="Enhanced Vegetation Index")

class PriceForecastRequest(BaseModel):
    commodity: str = Field(..., description="Commodity name (rice, wheat, maize, etc.)")
    days_ahead: int = Field(30, ge=1, le=365, description="Number of days to forecast ahead")

class RiskAssessmentRequest(BaseModel):
    crop_type: str = Field(..., description="Type of crop")
    temperature: float = Field(..., description="Temperature in Celsius")
    rainfall: float = Field(..., description="Rainfall in mm")
    humidity: float = Field(..., description="Relative humidity (%)")
    soil_ph: float = Field(..., description="Soil pH")
    organic_carbon: float = Field(..., description="Organic carbon (%)")
    price_volatility: float = Field(0.2, description="Price volatility (0-1)")
    demand_supply_ratio: float = Field(1.0, description="Demand/supply ratio")
    export_dependency: float = Field(0.3, description="Export dependency (0-1)")
    storage_capacity: float = Field(50.0, description="Storage capacity (%)")
    historical_infestation: float = Field(0.1, description="Historical pest infestation (0-1)")
    npk_levels: Dict[str, float] = Field(default_factory=lambda: {"N": 280, "P": 40, "K": 200})
    erosion_rate: float = Field(5.0, description="Soil erosion rate (tons/ha/year)")
    irrigation_availability: float = Field(60.0, description="Irrigation availability (mm)")
    crop_water_requirement: float = Field(100.0, description="Crop water requirement (mm)")
    groundwater_level: float = Field(5.0, description="Groundwater level (meters)")
    extreme_events: Dict[str, float] = Field(default_factory=dict)

class PortfolioOptimizationRequest(BaseModel):
    crops: List[str] = Field(..., description="List of crops to consider for optimization")
    max_total_area: float = Field(10.0, description="Maximum total area in hectares")
    min_diversity: int = Field(2, description="Minimum number of crops to include")
    max_risk_tolerance: float = Field(0.6, description="Maximum risk tolerance (0-1)")

# Health check endpoint
@app.get("/")
async def root():
    """Root endpoint with system information"""
    return {
        "message": "Agricultural Income AI Decision Support System API",
        "version": "1.0.0",
        "endpoints": {
            "crop_recommendation": "/api/crop/recommend",
            "yield_prediction": "/api/yield/predict",
            "price_forecast": "/api/price/forecast",
            "risk_assessment": "/api/risk/assess",
            "portfolio_optimization": "/api/portfolio/optimize",
            "system_health": "/api/health"
        }
    }

@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    models_status = {
        "crop_recommendation": "ready",
        "yield_prediction": "ready",
        "price_forecasting": "ready",
        "risk_assessment": "ready",
        "nsga2_optimizer": "ready"
    }
    
    return {
        "status": "healthy",
        "models": models_status,
        "timestamp": "2024-01-01T00:00:00Z"  # Would use datetime in production
    }

# Crop recommendation endpoint
@app.post("/api/crop/recommend")
async def recommend_crop(request: CropRecommendationRequest):
    """Get crop recommendation based on soil and weather conditions"""
    try:
        model = get_crop_model()
        
        # Prepare features
        features = [
            request.nitrogen,
            request.phosphorus,
            request.potassium,
            request.temperature,
            request.humidity,
            request.ph,
            request.rainfall
        ]
        
        # Get prediction
        prediction = model.predict([features])
        probabilities = model.predict_proba([features])
        
        # Get top 3 recommendations
        top_indices = probabilities[0].argsort()[-3:][::-1]
        top_crops = [model.classes_[i] for i in top_indices]
        top_probs = [float(probabilities[0][i]) for i in top_indices]
        
        recommendations = []
        for crop, prob in zip(top_crops, top_probs):
            recommendations.append({
                "crop": crop,
                "confidence": prob,
                "suitability": "high" if prob > 0.7 else "medium" if prob > 0.5 else "low"
            })
        
        return {
            "recommended_crop": prediction[0],
            "recommendations": recommendations,
            "input_features": request.dict()
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Crop recommendation error: {str(e)}")

# Yield prediction endpoint
@app.post("/api/yield/predict")
async def predict_yield(request: YieldPredictionRequest):
    """Predict crop yield based on input parameters"""
    try:
        model = get_yield_model()
        
        # Map crop type to encoded value
        crop_mapping = {
            'rice': 0, 'wheat': 1, 'maize': 2, 'cotton': 3,
            'soybean': 4, 'tomato': 5, 'onion': 6, 'potato': 7
        }
        crop_encoded = crop_mapping.get(request.crop_type.lower(), 0)
        
        # Prepare features in the exact format expected by the model
        # Based on yield_processed.csv columns: crop_encoded,soil_N,soil_P,soil_K,soil_pH,soil_OC,temperature,rainfall,ndvi,evi,irrigation_encoded,fertilizer_app
        features = {
            'crop_encoded': float(crop_encoded),
            'soil_N': float(request.nitrogen),
            'soil_P': float(request.phosphorus),
            'soil_K': float(request.potassium),
            'soil_pH': float(request.soil_ph),
            'soil_OC': float(request.organic_carbon),
            'temperature': float(request.temperature),
            'rainfall': float(request.rainfall),
            'ndvi': float(request.ndvi),
            'evi': float(request.evi),
            'irrigation_encoded': 2.0,  # Default: medium irrigation
            'fertilizer_app': 100.0  # Default fertilizer application
        }
        
        print(f"Yield prediction request for {request.crop_type}: {features}")
        
        # Get prediction
        prediction = model.predict(features)
        confidence_interval = model.predict_interval(features)
        
        print(f"Prediction result: {prediction}, interval: {confidence_interval}")
        
        # Handle both tuple/list and dictionary return formats
        if isinstance(confidence_interval, (list, tuple)) and len(confidence_interval) >= 2:
            lower_bound = float(confidence_interval[0])
            upper_bound = float(confidence_interval[1])
        elif isinstance(confidence_interval, dict):
            lower_bound = float(confidence_interval.get('lower_bound', confidence_interval.get('lower', prediction * 0.85)))
            upper_bound = float(confidence_interval.get('upper_bound', confidence_interval.get('upper', prediction * 1.15)))
        else:
            # Default 15% interval
            lower_bound = float(prediction * 0.85)
            upper_bound = float(prediction * 1.15)
        
        return {
            "predicted_yield_kg_per_ha": float(prediction),
            "confidence_interval": {
                "lower": lower_bound,
                "upper": upper_bound
            },
            "crop_type": request.crop_type,
            "units": "kg/ha"
        }
        
    except Exception as e:
        import traceback
        error_details = traceback.format_exc()
        print(f"Yield prediction error details: {error_details}")
        raise HTTPException(status_code=500, detail=f"Yield prediction error: {str(e)}")

# Price forecasting endpoint
@app.post("/api/price/forecast")
async def forecast_price(request: PriceForecastRequest):
    """Forecast commodity prices"""
    try:
        model = get_price_model()
        
        # Get forecast
        forecast = model.forecast(request.commodity, request.days_ahead)
        
        return {
            "commodity": request.commodity,
            "forecast_days": request.days_ahead,
            "current_price": forecast.get('current_price', 0),
            "forecast": forecast.get('forecast', []),
            "trend": forecast.get('trend', 'stable'),
            "confidence": forecast.get('confidence', 0.5)
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Price forecasting error: {str(e)}")

# Risk assessment endpoint
@app.post("/api/risk/assess")
async def assess_risk(request: RiskAssessmentRequest):
    """Assess composite risk for agricultural decision"""
    try:
        model = get_risk_model()
        
        # Prepare input data
        input_data = request.dict()
        
        # Get risk assessment
        risk_result = model.assess_composite_risk(input_data)
        
        return risk_result
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Risk assessment error: {str(e)}")

# Portfolio optimization endpoint
@app.post("/api/portfolio/optimize")
async def optimize_portfolio(request: PortfolioOptimizationRequest):
    """Optimize crop portfolio using NSGA-II algorithm"""
    try:
        optimizer = get_optimizer()
        
        # Prepare constraints
        constraints = {
            'max_total_area': request.max_total_area,
            'min_diversity': request.min_diversity,
            'max_risk_tolerance': request.max_risk_tolerance
        }
        
        # Get optimization result
        result = optimizer.optimize_portfolio(request.crops, constraints)
        
        return result
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Portfolio optimization error: {str(e)}")

# Batch prediction endpoint
@app.post("/api/batch/predict")
async def batch_predict(requests: List[Dict[str, Any]]):
    """Batch prediction for multiple inputs"""
    try:
        results = []
        
        for req in requests:
            prediction_type = req.get("type")
            
            if prediction_type == "crop_recommendation":
                # Handle crop recommendation
                crop_req = CropRecommendationRequest(**req.get("data", {}))
                model = get_crop_model()
                features = [
                    crop_req.nitrogen, crop_req.phosphorus, crop_req.potassium,
                    crop_req.temperature, crop_req.humidity, crop_req.ph, crop_req.rainfall
                ]
                prediction = model.predict([features])
                results.append({
                    "type": "crop_recommendation",
                    "prediction": prediction[0],
                    "input": req.get("data")
                })
                
            elif prediction_type == "yield_prediction":
                # Handle yield prediction
                yield_req = YieldPredictionRequest(**req.get("data", {}))
                model = get_yield_model()
                features = {
                    'crop_type': yield_req.crop_type,
                    'N': yield_req.nitrogen,
                    'P': yield_req.phosphorus,
                    'K': yield_req.potassium,
                    'temperature': yield_req.temperature,
                    'rainfall': yield_req.rainfall,
                    'soil_ph': yield_req.soil_ph,
                    'organic_carbon': yield_req.organic_carbon,
                    'ndvi': yield_req.ndvi,
                    'evi': yield_req.evi
                }
                prediction = model.predict(features)
                results.append({
                    "type": "yield_prediction",
                    "prediction": float(prediction),
                    "input": req.get("data")
                })
                
            else:
                results.append({
                    "type": prediction_type,
                    "error": "Unsupported prediction type",
                    "input": req.get("data")
                })
        
        return {"results": results}
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Batch prediction error: {str(e)}")

if __name__ == "__main__":
    uvicorn.run(
        "backend.api.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )