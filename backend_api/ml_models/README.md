# ML Models Training

## Overview

This directory contains training scripts for the Agricultural Income Optimization System models as specified in the PDF document.

## Models to Train

Based on the PDF, we need to train:

1. **Crop Recommendation Engine** (Module 1)
   - Random Forest
   - XGBoost
   - Neural Network
   - Ensemble Model

2. **Yield Prediction Engine** (Module 2) - *To be implemented*
   - LSTM/Transformer for time-series
   - Satellite image analysis
   - Fusion model

3. **Price Forecasting Engine** (Module 3) - *To be implemented*
   - ARIMA/SARIMA
   - LSTM with attention
   - Prophet
   - GARCH for volatility

4. **Risk Assessment** (Module 4) - *To be implemented*
   - Multi-objective optimization
   - Reinforcement Learning

## Current Implementation

### Crop Recommendation Model

**File:** `train_crop_recommendation.py`

**Features Used:**
- Soil parameters: nitrogen, phosphorus, potassium, pH, organic carbon, electrical conductivity
- Climate: temperature, humidity, rainfall
- Farm characteristics: farm size, irrigation availability

**Models:**
- Random Forest (200 trees, max_depth=20)
- XGBoost (200 estimators, learning_rate=0.1)
- Neural Network (128-64-32 hidden layers)
- Ensemble (weighted voting)

## Training Instructions

### 1. Install Additional Dependencies

```bash
cd backend_api
.\venv\Scripts\Activate.ps1
pip install xgboost pandas scikit-learn
```

### 2. Prepare Data

**Option A: Use Real Datasets**

Download data from:
- **ICAR**: icar.org.in, krishi.icar.gov.in
- **IMD**: imdpune.gov.in (weather data)
- **AGMARKNET**: agmarknet.gov.in (price data)

Format your CSV with columns:
```
nitrogen,phosphorus,potassium,temperature,humidity,ph,rainfall,
organic_carbon,electrical_conductivity,farm_size,irrigation_available,crop
```

**Option B: Generate Synthetic Data (for testing)**

The training script will automatically generate synthetic data if no CSV file is provided.

### 3. Train the Model

```bash
cd backend_api/ml_models
python train_crop_recommendation.py
```

Or with your data file:
```bash
python train_crop_recommendation.py --data_path path/to/your/data.csv
```

### 4. Verify Model

After training, the model will be saved to:
- `ml_models/crop_recommendation_model.pkl` (main model)
- `ml_models/all_models.pkl` (all models)

The backend will automatically load this model on startup.

## Data Collection

**File:** `data_collection.py`

This script provides utilities to collect data from:
- IMD (India Meteorological Department)
- AGMARKNET (Agricultural Market Intelligence)
- ICAR (Indian Council of Agricultural Research)

**Note:** Most of these require API registration or data partnerships.

To generate a sample training dataset:
```bash
python data_collection.py
```

## Expected Data Sources (from PDF)

### Primary Datasets:

1. **IMD Weather Data**
   - Source: imdpune.gov.in
   - Gridded rainfall, temperature (1901-present)
   - Resolution: 0.25° x 0.25°

2. **AGMARKNET**
   - Source: agmarknet.gov.in
   - Daily commodity prices across 3000+ markets
   - API available

3. **ICAR Research Data**
   - Source: icar.org.in, krishi.icar.gov.in
   - Crop variety yields, pest data, soil reports

4. **Satellite Imagery**
   - Sentinel-2 (ESA): scihub.copernicus.eu
   - MODIS (NASA): EarthData
   - Free access via Google Earth Engine

5. **Soil Data**
   - Soil Health Card Data (State agriculture departments)
   - ISRIC Soil Data: soilgrids.org

## Model Performance

After training, you should see:
- Cross-validation accuracy scores
- Test set accuracy
- Classification reports
- Confusion matrices

**Target Performance (from PDF):**
- Crop Recommendation: >85% accuracy
- Yield Prediction: R² > 0.75
- Price Forecasting: MAPE < 15%

## Next Steps

1. **Collect Real Data**: Replace synthetic data with actual datasets
2. **Implement Yield Prediction**: Add LSTM/Transformer models
3. **Implement Price Forecasting**: Add time-series models
4. **Add Risk Assessment**: Implement multi-objective optimization
5. **Fine-tune Models**: Hyperparameter optimization
6. **Add Explainability**: SHAP, LIME for model interpretation

## Notes

- Current implementation uses synthetic data for demonstration
- For production, train on real agricultural datasets
- Models are saved in pickle format for easy loading
- The backend service automatically loads the trained model

## Troubleshooting

**Import errors:**
```bash
pip install xgboost pandas scikit-learn numpy
```

**Memory errors:**
- Reduce dataset size
- Use smaller model parameters
- Process data in batches

**Low accuracy:**
- Collect more training data
- Feature engineering
- Hyperparameter tuning
- Try different model architectures



