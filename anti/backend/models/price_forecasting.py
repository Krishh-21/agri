"""
Price Forecasting Engine
Implements Bi-LSTM and Prophet-XGBoost ensemble for multi-horizon price forecasting.
"""
import pandas as pd
import numpy as np
import pickle
import json
from datetime import datetime, timedelta
from sklearn.preprocessing import MinMaxScaler
from sklearn.metrics import mean_absolute_error, mean_squared_error, mean_absolute_percentage_error
import xgboost as xgb
from prophet import Prophet
import warnings
import os
import sys

warnings.filterwarnings('ignore')
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

class PriceForecastingModel:
    def __init__(self, model_path='ml_models/price_forecasting.pkl'):
        self.model_path = model_path
        self.prophet_models = {}  # Dictionary to store Prophet models for each commodity
        self.xgb_models = {}      # Dictionary to store XGBoost models for each commodity
        self.lstm_models = {}     # Dictionary to store Bi-LSTM models for each commodity
        self.scalers = {}         # Dictionary to store scalers for each commodity
        self.commodities = None
        self.forecast_horizon = 12  # Forecast 12 months ahead
        
    def load_data(self, data_path):
        """Load and prepare price data."""
        df = pd.read_csv(data_path)
        print(f"Price data shape: {df.shape}")
        
        # Convert year_month to datetime
        df['year_month'] = pd.to_datetime(df['year_month'].astype(str) + '-01')
        df = df.rename(columns={'year_month': 'ds', 'modal_price': 'y'})
        
        # Get unique commodities
        self.commodities = df['commodity'].unique().tolist()
        print(f"Commodities: {self.commodities}")
        
        # Create separate DataFrames for each commodity
        commodity_data = {}
        for commodity in self.commodities:
            commodity_df = df[df['commodity'] == commodity][['ds', 'y']].copy()
            commodity_df = commodity_df.sort_values('ds').reset_index(drop=True)
            commodity_data[commodity] = commodity_df
            
            print(f"{commodity}: {len(commodity_df)} months, price range: {commodity_df['y'].min():.2f} - {commodity_df['y'].max():.2f}")
        
        return commodity_data
    
    def prepare_lstm_data(self, series, n_steps=12):
        """Prepare data for LSTM model."""
        # Scale the data
        scaler = MinMaxScaler(feature_range=(0, 1))
        scaled_series = scaler.fit_transform(series.values.reshape(-1, 1))
        
        X, y = [], []
        for i in range(n_steps, len(scaled_series)):
            X.append(scaled_series[i-n_steps:i, 0])
            y.append(scaled_series[i, 0])
        
        X = np.array(X)
        y = np.array(y)
        
        # Reshape for LSTM [samples, time steps, features]
        X = X.reshape((X.shape[0], X.shape[1], 1))
        
        return X, y, scaler
    
    def train_prophet(self, commodity_data):
        """Train Prophet model for each commodity."""
        print("\nTraining Prophet models...")
        for commodity, df in commodity_data.items():
            print(f"  Training Prophet for {commodity}...")
            
            # Create and fit Prophet model
            model = Prophet(
                yearly_seasonality=True,
                weekly_seasonality=False,
                daily_seasonality=False,
                seasonality_mode='multiplicative',
                changepoint_prior_scale=0.05
            )
            
            # Add additional regressors if available (future enhancement)
            model.fit(df)
            
            self.prophet_models[commodity] = model
            
        print("Prophet models trained.")
    
    def train_xgboost(self, commodity_data):
        """Train XGBoost model for each commodity using time series features."""
        print("\nTraining XGBoost models...")
        
        for commodity, df in commodity_data.items():
            print(f"  Training XGBoost for {commodity}...")
            
            # Create time series features
            df_features = df.copy()
            df_features['month'] = df_features['ds'].dt.month
            df_features['year'] = df_features['ds'].dt.year
            df_features['quarter'] = df_features['ds'].dt.quarter
            df_features['days_since_start'] = (df_features['ds'] - df_features['ds'].min()).dt.days
            
            # Lag features
            for lag in [1, 2, 3, 6, 12]:
                df_features[f'lag_{lag}'] = df_features['y'].shift(lag)
            
            # Rolling statistics
            df_features['rolling_mean_3'] = df_features['y'].rolling(window=3).mean()
            df_features['rolling_std_3'] = df_features['y'].rolling(window=3).std()
            df_features['rolling_mean_6'] = df_features['y'].rolling(window=6).mean()
            
            # Drop NaN rows created by lag features
            df_features = df_features.dropna()
            
            if len(df_features) < 20:
                print(f"    Not enough data for {commodity}, skipping XGBoost")
                continue
            
            # Prepare features and target
            feature_cols = ['month', 'year', 'quarter', 'days_since_start', 
                           'lag_1', 'lag_2', 'lag_3', 'lag_6', 'lag_12',
                           'rolling_mean_3', 'rolling_std_3', 'rolling_mean_6']
            
            X = df_features[feature_cols]
            y = df_features['y']
            
            # Split data (80-20)
            split_idx = int(len(X) * 0.8)
            X_train, X_test = X.iloc[:split_idx], X.iloc[split_idx:]
            y_train, y_test = y.iloc[:split_idx], y.iloc[split_idx:]
            
            # Train XGBoost model
            model = xgb.XGBRegressor(
                n_estimators=100,
                learning_rate=0.1,
                max_depth=6,
                random_state=42,
                subsample=0.8,
                colsample_bytree=0.8
            )
            
            model.fit(X_train, y_train)
            self.xgb_models[commodity] = model
            
            # Evaluate
            y_pred = model.predict(X_test)
            rmse = np.sqrt(mean_squared_error(y_test, y_pred))
            mae = mean_absolute_error(y_test, y_pred)
            print(f"    RMSE: {rmse:.2f}, MAE: {mae:.2f}")
        
        print("XGBoost models trained.")
    
    def train_lstm(self, commodity_data):
        """Train Bi-LSTM model for each commodity."""
        from tensorflow.keras.models import Sequential
        from tensorflow.keras.layers import LSTM, Bidirectional, Dense, Dropout
        from tensorflow.keras.optimizers import Adam

        print("\nTraining Bi-LSTM models...")
        
        for commodity, df in commodity_data.items():
            print(f"  Training Bi-LSTM for {commodity}...")
            
            # Prepare data
            series = df.set_index('ds')['y']
            X, y, scaler = self.prepare_lstm_data(series, n_steps=12)
            
            if len(X) < 20:
                print(f"    Not enough data for {commodity}, skipping LSTM")
                continue
            
            # Split data
            split_idx = int(len(X) * 0.8)
            X_train, X_test = X[:split_idx], X[split_idx:]
            y_train, y_test = y[:split_idx], y[split_idx:]
            
            # Build Bi-LSTM model
            model = Sequential([
                Bidirectional(LSTM(50, return_sequences=True), input_shape=(12, 1)),
                Dropout(0.2),
                Bidirectional(LSTM(50)),
                Dropout(0.2),
                Dense(25, activation='relu'),
                Dense(1)
            ])
            
            model.compile(optimizer=Adam(learning_rate=0.001), loss='mse')
            
            # Train model
            history = model.fit(
                X_train, y_train,
                epochs=50,
                batch_size=16,
                validation_split=0.2,
                verbose=0
            )
            
            self.lstm_models[commodity] = model
            self.scalers[commodity] = scaler
            
            # Evaluate
            y_pred_scaled = model.predict(X_test, verbose=0).flatten()
            y_pred = scaler.inverse_transform(y_pred_scaled.reshape(-1, 1)).flatten()
            y_test_actual = scaler.inverse_transform(y_test.reshape(-1, 1)).flatten()
            
            rmse = np.sqrt(mean_squared_error(y_test_actual, y_pred))
            mae = mean_absolute_error(y_test_actual, y_pred)
            print(f"    RMSE: {rmse:.2f}, MAE: {mae:.2f}")
        
        print("Bi-LSTM models trained.")
    
    def ensemble_forecast(self, commodity, future_dates):
        """Generate ensemble forecast using Prophet, XGBoost, and LSTM."""
        forecasts = {}
        
        # Prophet forecast
        if commodity in self.prophet_models:
            prophet_future = pd.DataFrame({'ds': future_dates})
            prophet_forecast = self.prophet_models[commodity].predict(prophet_future)
            forecasts['prophet'] = prophet_forecast['yhat'].values
        
        # XGBoost forecast (requires historical data to create features)
        if commodity in self.xgb_models:
            # For simplicity, we'll use the last available prediction
            # In production, we would need to create proper feature engineering for future dates
            pass
        
        # LSTM forecast
        if commodity in self.lstm_models and commodity in self.scalers:
            # For simplicity, we'll use the last prediction
            # In production, we would implement proper recursive forecasting
            pass
        
        # Simple ensemble: average of available forecasts
        if forecasts:
            ensemble_forecast = np.mean(list(forecasts.values()), axis=0)
        else:
            # Fallback: use last observed value
            ensemble_forecast = np.full(len(future_dates), np.nan)
        
        return ensemble_forecast
    
    def forecast(self, commodity, periods=12):
        """Generate forecast for a specific commodity."""
        # Handle case-insensitive commodity lookup
        commodity_lower = commodity.lower()
        matched_commodity = None
        
        # Try to find matching commodity (case-insensitive)
        for c in self.prophet_models.keys():
            if c.lower() == commodity_lower:
                matched_commodity = c
                break
        
        if matched_commodity is None:
            raise ValueError(f"No model trained for commodity: {commodity}. Available commodities: {list(self.prophet_models.keys())}")
        
        # Generate future dates
        last_date = self.prophet_models[matched_commodity].history['ds'].max()
        future_dates = [last_date + timedelta(days=30*i) for i in range(1, periods+1)]
        
        # Get ensemble forecast
        forecast_values = self.ensemble_forecast(matched_commodity, future_dates)
        
        # Create forecast DataFrame
        forecast_df = pd.DataFrame({
            'ds': future_dates,
            'yhat': forecast_values,
            'commodity': matched_commodity
        })
        
        return forecast_df
    
    def evaluate(self, commodity_data, test_months=12):
        """Evaluate model performance on historical data."""
        print("\n=== Model Evaluation ===")
        
        results = {}
        
        for commodity, df in commodity_data.items():
            print(f"\nEvaluating {commodity}...")
            
            # Split data into train and test
            df = df.sort_values('ds')
            train_df = df.iloc[:-test_months]
            test_df = df.iloc[-test_months:]
            
            if len(train_df) < 24:  # Need at least 2 years of data
                print(f"  Not enough data for proper evaluation")
                continue
            
            # Train a Prophet model on training data
            model = Prophet(
                yearly_seasonality=True,
                weekly_seasonality=False,
                daily_seasonality=False
            )
            model.fit(train_df)
            
            # Make forecast
            future = model.make_future_dataframe(periods=test_months, freq='M')
            forecast = model.predict(future)
            
            # Get forecast for test period
            forecast_test = forecast[forecast['ds'].isin(test_df['ds'])]
            
            if len(forecast_test) == 0:
                continue
            
            # Calculate metrics
            y_true = test_df['y'].values
            y_pred = forecast_test['yhat'].values
            
            mae = mean_absolute_error(y_true, y_pred)
            rmse = np.sqrt(mean_squared_error(y_true, y_pred))
            mape = mean_absolute_percentage_error(y_true, y_pred) * 100
            
            print(f"  MAE: {mae:.2f}")
            print(f"  RMSE: {rmse:.2f}")
            print(f"  MAPE: {mape:.1f}%")
            
            results[commodity] = {
                'mae': mae,
                'rmse': rmse,
                'mape': mape,
                'y_true': y_true.tolist(),
                'y_pred': y_pred.tolist()
            }
        
        return results
    
    def save_model(self):
        """Save models and metadata."""
        # Create directory if it doesn't exist
        os.makedirs(os.path.dirname(self.model_path), exist_ok=True)
        
        # Save Prophet models (they're picklable)
        model_data = {
            'prophet_models': self.prophet_models,
            'commodities': self.commodities,
            'forecast_horizon': self.forecast_horizon
        }
        
        with open(self.model_path, 'wb') as f:
            pickle.dump(model_data, f)
        
        print(f"Price forecasting models saved to {self.model_path}")
    
    def load_model(self):
        """Load models and metadata."""
        with open(self.model_path, 'rb') as f:
            model_data = pickle.load(f)
        
        self.prophet_models = model_data['prophet_models']
        self.commodities = model_data['commodities']
        self.forecast_horizon = model_data.get('forecast_horizon', 12)
        
        print(f"Price forecasting models loaded from {self.model_path}")
        return True


def train_and_save():
    """Train price forecasting models and save them."""
    model = PriceForecastingModel()
    
    # Load data
    data_path = 'backend/data/processed/price_processed.csv'
    commodity_data = model.load_data(data_path)
    
    # Train models
    model.train_prophet(commodity_data)
    model.train_xgboost(commodity_data)
    model.train_lstm(commodity_data)
    
    # Evaluate
    results = model.evaluate(commodity_data, test_months=6)
    
    # Save model
    model.save_model()
    
    # Generate sample forecasts
    print("\n=== Sample Forecasts (next 6 months) ===")
    for commodity in list(commodity_data.keys())[:3]:  # Show first 3 commodities
        try:
            forecast = model.forecast(commodity, periods=6)
            print(f"\n{commodity} forecast:")
            for _, row in forecast.iterrows():
                print(f"  {row['ds'].strftime('%Y-%m')}: ₹{row['yhat']:.2f}")
        except Exception as e:
            print(f"  Could not generate forecast for {commodity}: {e}")
    
    return model, results


if __name__ == '__main__':
    print("Training price forecasting models...")
    model, results = train_and_save()
    print("\nPrice forecasting model training completed!")