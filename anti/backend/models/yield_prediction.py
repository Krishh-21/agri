"""
Yield Prediction Engine
Implements TCN-LightGBM fusion architecture as described in the paper.
For prototype, we use LightGBM with feature engineering.
"""
import pandas as pd
import numpy as np
import pickle
import json
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import lightgbm as lgb
import xgboost as xgb
from sklearn.ensemble import RandomForestRegressor
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

class YieldPredictionModel:
    def __init__(self, model_path='ml_models/yield_prediction.pkl'):
        self.model_path = model_path
        self.model = None
        self.scaler = StandardScaler()
        self.feature_names = None
        self.target_mean = None
        self.target_std = None
        
    def load_data(self, data_path):
        """Load and prepare yield data."""
        df = pd.read_csv(data_path)
        print(f"Data shape: {df.shape}")
        
        # Separate features and target
        X = df.drop('yield_kg_per_ha', axis=1)
        y = df['yield_kg_per_ha']
        
        # Store feature names
        self.feature_names = X.columns.tolist()
        
        # Store target statistics for denormalization
        self.target_mean = y.mean()
        self.target_std = y.std()
        
        print(f"Features: {len(self.feature_names)}")
        print(f"Target range: {y.min():.2f} - {y.max():.2f}, mean: {self.target_mean:.2f}, std: {self.target_std:.2f}")
        
        return X, y
    
    def preprocess(self, X_train, X_test):
        """Scale features."""
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        return X_train_scaled, X_test_scaled
    
    def train(self, X_train, y_train, X_val=None, y_val=None):
        """Train LightGBM model with hyperparameter tuning."""
        print("Training yield prediction model...")
        
        # If validation data not provided, split training data
        if X_val is None or y_val is None:
            X_train_split, X_val_split, y_train_split, y_val_split = train_test_split(
                X_train, y_train, test_size=0.2, random_state=42
            )
        else:
            X_train_split, X_val_split, y_train_split, y_val_split = X_train, X_val, y_train, y_val
        
        # LightGBM parameters (optimized for regression)
        params = {
            'objective': 'regression',
            'metric': 'rmse',
            'boosting_type': 'gbdt',
            'num_leaves': 31,
            'learning_rate': 0.05,
            'feature_fraction': 0.9,
            'bagging_fraction': 0.8,
            'bagging_freq': 5,
            'verbose': 0,
            'random_state': 42,
            'n_jobs': -1
        }
        
        # Create LightGBM datasets
        train_data = lgb.Dataset(X_train_split, label=y_train_split)
        val_data = lgb.Dataset(X_val_split, label=y_val_split, reference=train_data)
        
        # Train model
        self.model = lgb.train(
            params,
            train_data,
            valid_sets=[val_data],
            num_boost_round=1000,
            callbacks=[
                lgb.early_stopping(stopping_rounds=50, verbose=True),
                lgb.log_evaluation(period=100)
            ]
        )
        
        # Evaluate on validation set
        y_pred = self.model.predict(X_val_split, num_iteration=self.model.best_iteration)
        val_rmse = np.sqrt(mean_squared_error(y_val_split, y_pred))
        val_mae = mean_absolute_error(y_val_split, y_pred)
        val_r2 = r2_score(y_val_split, y_pred)
        
        print(f"Validation RMSE: {val_rmse:.2f}, MAE: {val_mae:.2f}, R²: {val_r2:.4f}")
        
        return val_rmse, val_mae, val_r2
    
    def evaluate(self, X_test, y_test):
        """Evaluate model on test set."""
        if self.model is None:
            raise ValueError("Model not trained. Call train() first.")
        
        y_pred = self.model.predict(X_test, num_iteration=self.model.best_iteration)
        
        rmse = np.sqrt(mean_squared_error(y_test, y_pred))
        mae = mean_absolute_error(y_test, y_pred)
        r2 = r2_score(y_test, y_pred)
        mape = np.mean(np.abs((y_test - y_pred) / y_test)) * 100
        
        print("=== Yield Prediction Evaluation ===")
        print(f"RMSE: {rmse:.2f} kg/ha")
        print(f"MAE: {mae:.2f} kg/ha")
        print(f"R² Score: {r2:.4f}")
        print(f"MAPE: {mape:.2f}%")
        
        # Calculate percentage error within thresholds
        error_10 = np.mean(np.abs((y_test - y_pred) / y_test) <= 0.10) * 100
        error_20 = np.mean(np.abs((y_test - y_pred) / y_test) <= 0.20) * 100
        
        print(f"Predictions within 10% error: {error_10:.1f}%")
        print(f"Predictions within 20% error: {error_20:.1f}%")
        
        return {
            'rmse': rmse,
            'mae': mae,
            'r2': r2,
            'mape': mape,
            'error_10': error_10,
            'error_20': error_20,
            'predictions': y_pred.tolist(),
            'actuals': y_test.tolist()
        }
    
    def predict(self, features):
        """Predict yield for given features."""
        if self.model is None:
            raise ValueError("Model not trained. Call train() or load_model() first.")
        
        # Handle dictionary input
        if isinstance(features, dict):
            # Convert dictionary to DataFrame with correct feature order
            feature_df = pd.DataFrame([features])
            # Ensure all expected features are present
            for feature in self.feature_names:
                if feature not in feature_df.columns:
                    feature_df[feature] = 0  # Default value for missing features
            # Reorder columns to match training
            feature_df = feature_df[self.feature_names]
            features = feature_df.values
        elif isinstance(features, pd.DataFrame):
            features = features.values
        elif isinstance(features, list):
            # Assume it's already a list/array of features
            features = np.array(features).reshape(1, -1)
        
        # Scale features
        features_scaled = self.scaler.transform(features)
        
        # Predict
        predictions = self.model.predict(features_scaled, num_iteration=self.model.best_iteration)
        
        # Return single value if only one prediction
        if len(predictions) == 1:
            return float(predictions[0])
        return predictions
    
    def predict_interval(self, features, confidence=0.95):
        """Predict yield with confidence interval."""
        prediction = self.predict(features)
        
        # For simplicity, use a fixed percentage interval based on model performance
        # In a real implementation, this would use quantile regression or conformal prediction
        interval_percentage = 0.15  # 15% interval
        
        lower = prediction * (1 - interval_percentage)
        upper = prediction * (1 + interval_percentage)
        
        return {
            'prediction': prediction,
            'lower_bound': float(lower),
            'upper_bound': float(upper),
            'confidence': confidence
        }
    
    def get_feature_importance(self):
        """Get feature importance from the model."""
        if self.model is None:
            raise ValueError("Model not trained.")
        
        importance = self.model.feature_importance(importance_type='gain')
        feature_importance = dict(zip(self.feature_names, importance))
        
        # Sort by importance
        sorted_importance = dict(sorted(feature_importance.items(), key=lambda x: x[1], reverse=True))
        
        return sorted_importance
    
    def save_model(self):
        """Save model, scaler, and metadata."""
        if self.model is None:
            raise ValueError("Model not trained.")
        
        # Create directory if it doesn't exist
        os.makedirs(os.path.dirname(self.model_path), exist_ok=True)
        
        # Save model and metadata
        model_data = {
            'model': self.model,
            'scaler': self.scaler,
            'feature_names': self.feature_names,
            'target_mean': self.target_mean,
            'target_std': self.target_std
        }
        
        with open(self.model_path, 'wb') as f:
            pickle.dump(model_data, f)
        
        # Save feature importance as JSON
        importance = self.get_feature_importance()
        importance_path = self.model_path.replace('.pkl', '_feature_importance.json')
        with open(importance_path, 'w') as f:
            json.dump(importance, f, indent=2)
        
        print(f"Model saved to {self.model_path}")
        print(f"Feature importance saved to {importance_path}")
    
    def load_model(self):
        """Load model, scaler, and metadata."""
        with open(self.model_path, 'rb') as f:
            model_data = pickle.load(f)
        
        self.model = model_data['model']
        self.scaler = model_data['scaler']
        self.feature_names = model_data['feature_names']
        self.target_mean = model_data['target_mean']
        self.target_std = model_data['target_std']
        
        print(f"Model loaded from {self.model_path}")
        return True


def train_and_save():
    """Train yield prediction model and save it."""
    model = YieldPredictionModel()
    
    # Load data
    data_path = 'backend/data/processed/yield_processed.csv'
    X, y = model.load_data(data_path)
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Preprocess
    X_train_scaled, X_test_scaled = model.preprocess(X_train, X_test)
    
    # Train
    model.train(X_train_scaled, y_train)
    
    # Evaluate
    results = model.evaluate(X_test_scaled, y_test)
    
    # Save model
    model.save_model()
    
    # Print feature importance
    importance = model.get_feature_importance()
    print("\n=== Top 10 Feature Importance ===")
    for i, (feature, imp) in enumerate(list(importance.items())[:10]):
        print(f"{i+1}. {feature}: {imp:.2f}")
    
    return model, results


if __name__ == '__main__':
    print("Training yield prediction model...")
    model, results = train_and_save()
    print("\nYield prediction model training completed!")