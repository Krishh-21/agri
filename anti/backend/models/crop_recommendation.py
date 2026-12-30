"""
Crop Recommendation Engine
Implements a hybrid stacking model as described in the paper.
For prototype, we use XGBoost with feature engineering.
"""
import pandas as pd
import numpy as np
import pickle
import json
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score, f1_score
import xgboost as xgb
import lightgbm as lgb
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

class CropRecommendationModel:
    def __init__(self, model_path='ml_models/crop_recommendation.pkl'):
        self.model_path = model_path
        self.model = None
        self.scaler = StandardScaler()
        self.label_encoder = LabelEncoder()
        self.feature_names = None
        self.classes_ = None
        
    def load_data(self, data_path):
        """Load processed crop data."""
        df = pd.read_csv(data_path)
        print(f"Data shape: {df.shape}")
        # Features: N, P, K, temperature, humidity, ph, rainfall
        # Target: label_encoded
        self.feature_names = ['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall']
        X = df[self.feature_names].values
        # Use label column for mapping if exists
        if 'label' in df.columns:
            self.original_labels = df['label'].values
            # Fit label encoder on original labels
            self.label_encoder.fit(self.original_labels)
            self.classes_ = self.label_encoder.classes_
            y = self.label_encoder.transform(self.original_labels)
        else:
            y = df['label_encoded'].values
            # Create mapping from encoded to string labels (if not available, use numeric)
            unique_y = np.unique(y)
            self.classes_ = np.array([f'class_{int(c)}' for c in unique_y])
        return X, y
    
    def preprocess(self, X_train, X_test):
        """Scale features."""
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        return X_train_scaled, X_test_scaled
    
    def train(self, X_train, y_train, X_val=None, y_val=None):
        """Train XGBoost classifier (simplified version)."""
        # Use XGBoost as per paper's stacking ensemble
        self.model = xgb.XGBClassifier(
            n_estimators=500,
            max_depth=8,
            learning_rate=0.05,
            subsample=0.8,
            colsample_bytree=0.8,
            random_state=42,
            use_label_encoder=False,
            eval_metric='mlogloss',
            early_stopping_rounds=20
        )
        if X_val is not None and y_val is not None:
            self.model.fit(X_train, y_train, eval_set=[(X_val, y_val)], verbose=False)
        else:
            self.model.fit(X_train, y_train)
        
        # Evaluate on validation if provided
        if X_val is not None and y_val is not None:
            y_pred = self.model.predict(X_val)
            acc = accuracy_score(y_val, y_pred)
            f1 = f1_score(y_val, y_pred, average='weighted')
            print(f"Validation Accuracy: {acc:.4f}, F1-score: {f1:.4f}")
    
    def evaluate(self, X_test, y_test):
        """Evaluate model performance."""
        y_pred = self.model.predict(X_test)
        acc = accuracy_score(y_test, y_pred)
        f1 = f1_score(y_test, y_pred, average='weighted')
        print("=== Classification Report ===")
        # Ensure target_names are strings
        target_names = [str(c) for c in self.classes_]
        print(classification_report(y_test, y_pred, target_names=target_names))
        print(f"Test Accuracy: {acc:.4f}, F1-score: {f1:.4f}")
        return acc, f1
    
    def predict(self, features):
        """Predict crop label for given features."""
        if self.model is None:
            self.load_model()
        # features: list or array of shape (n_samples, n_features)
        features_scaled = self.scaler.transform(features)
        preds = self.model.predict(features_scaled)
        # Decode labels
        if self.label_encoder:
            preds_labels = self.label_encoder.inverse_transform(preds)
        else:
            preds_labels = preds
        return preds_labels
    
    def predict_proba(self, features):
        """Predict probabilities for each crop."""
        features_scaled = self.scaler.transform(features)
        probs = self.model.predict_proba(features_scaled)
        return probs
    
    def save_model(self):
        """Save model, scaler, and label encoder."""
        os.makedirs(os.path.dirname(self.model_path), exist_ok=True)
        with open(self.model_path, 'wb') as f:
            pickle.dump({
                'model': self.model,
                'scaler': self.scaler,
                'label_encoder': self.label_encoder,
                'feature_names': self.feature_names,
                'classes': self.classes_
            }, f)
        print(f"Model saved to {self.model_path}")
    
    def load_model(self):
        """Load model from disk."""
        with open(self.model_path, 'rb') as f:
            data = pickle.load(f)
        self.model = data['model']
        self.scaler = data['scaler']
        self.label_encoder = data['label_encoder']
        self.feature_names = data['feature_names']
        self.classes_ = data['classes']
        print(f"Model loaded from {self.model_path}")

def train_and_save():
    """Train model on processed data and save."""
    data_path = 'backend/data/processed/crop_processed.csv'
    model = CropRecommendationModel()
    X, y = model.load_data(data_path)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    X_train_scaled, X_test_scaled = model.preprocess(X_train, X_test)
    model.train(X_train_scaled, y_train, X_test_scaled, y_test)
    model.evaluate(X_test_scaled, y_test)
    model.save_model()
    
    # Also save a sample prediction for testing
    sample = np.array([[50, 30, 40, 25, 70, 6.5, 200]])
    pred = model.predict(sample)
    print(f"Sample prediction: {pred}")
    
    # Save feature importance
    if hasattr(model.model, 'feature_importances_'):
        importances = model.model.feature_importances_
        # Convert numpy float32 to Python float for JSON serialization
        feat_imp = {k: float(v) for k, v in zip(model.feature_names, importances)}
        with open('ml_models/crop_feature_importance.json', 'w') as f:
            json.dump(feat_imp, f, indent=2)
        print("Feature importance saved.")

if __name__ == '__main__':
    train_and_save()