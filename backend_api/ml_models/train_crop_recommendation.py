"""
Train Crop Recommendation Model
Based on the Agricultural Income Optimization System PDF specifications

This script trains models using:
- Soil parameters (pH, NPK, organic carbon, electrical conductivity)
- Climate data (Temperature, rainfall, humidity)
- Farm characteristics (Size, irrigation, location)
- Market signals (Price trends, demand indicators)

Models: Random Forest, XGBoost, Neural Network (as per PDF)
"""
import sys
import os
# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pandas as pd
import numpy as np
import pickle
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import accuracy_score, classification_report
import xgboost as xgb
from sklearn.neural_network import MLPClassifier
import warnings
warnings.filterwarnings('ignore')


class CropRecommendationTrainer:
    """Train crop recommendation models as per PDF specifications"""
    
    def __init__(self):
        self.models = {}
        self.scaler = StandardScaler()
        self.label_encoder = LabelEncoder()
        self.feature_names = [
            'nitrogen', 'phosphorus', 'potassium',
            'temperature', 'humidity', 'ph', 'rainfall',
            'organic_carbon', 'electrical_conductivity',
            'farm_size', 'irrigation_available'
        ]
        self.crop_labels = [
            "rice", "maize", "chickpea", "kidneybeans", "pigeonpeas",
            "mothbeans", "mungbean", "blackgram", "lentil", "pomegranate",
            "banana", "mango", "grapes", "watermelon", "muskmelon",
            "apple", "orange", "papaya", "coconut", "cotton", "jute", "coffee"
        ]
    
    def load_or_generate_data(self, data_path=None):
        """
        Load data from CSV file or generate synthetic data for training
        
        Expected CSV format:
        nitrogen,phosphorus,potassium,temperature,humidity,ph,rainfall,
        organic_carbon,electrical_conductivity,farm_size,irrigation_available,crop
        
        If data_path is None, generates synthetic training data based on
        agricultural research data patterns
        """
        if data_path and os.path.exists(data_path):
            print(f"Loading data from {data_path}")
            df = pd.read_csv(data_path)
        else:
            print("No data file found. Generating synthetic training data...")
            print("NOTE: For production, use real datasets from:")
            print("  - ICAR (Indian Council of Agricultural Research)")
            print("  - IMD (India Meteorological Department)")
            print("  - AGMARKNET (Agricultural Market Intelligence Centre)")
            df = self._generate_synthetic_data()
        
        return df
    
    def _generate_synthetic_data(self, n_samples=2000):
        """
        Generate synthetic training data based on agricultural research patterns
        This is for demonstration. Replace with real datasets when available.
        """
        np.random.seed(42)
        data = []
        
        # Crop-specific parameter ranges based on agricultural research
        crop_params = {
            'rice': {
                'nitrogen': (50, 100), 'phosphorus': (20, 50), 'potassium': (30, 70),
                'temperature': (20, 35), 'humidity': (70, 90), 'ph': (5.0, 7.5),
                'rainfall': (150, 300), 'organic_carbon': (0.5, 2.0)
            },
            'maize': {
                'nitrogen': (60, 120), 'phosphorus': (25, 60), 'potassium': (40, 80),
                'temperature': (18, 30), 'humidity': (50, 80), 'ph': (5.5, 7.5),
                'rainfall': (50, 150), 'organic_carbon': (0.4, 1.8)
            },
            'wheat': {
                'nitrogen': (40, 90), 'phosphorus': (20, 50), 'potassium': (30, 60),
                'temperature': (15, 25), 'humidity': (40, 70), 'ph': (6.0, 7.5),
                'rainfall': (30, 100), 'organic_carbon': (0.5, 2.0)
            },
            'cotton': {
                'nitrogen': (50, 100), 'phosphorus': (20, 45), 'potassium': (35, 70),
                'temperature': (20, 35), 'humidity': (50, 80), 'ph': (5.5, 8.0),
                'rainfall': (50, 150), 'organic_carbon': (0.3, 1.5)
            },
            'chickpea': {
                'nitrogen': (30, 70), 'phosphorus': (15, 40), 'potassium': (25, 50),
                'temperature': (15, 30), 'humidity': (40, 70), 'ph': (6.0, 8.0),
                'rainfall': (30, 80), 'organic_carbon': (0.4, 1.5)
            },
            'sugarcane': {
                'nitrogen': (80, 150), 'phosphorus': (30, 70), 'potassium': (50, 100),
                'temperature': (25, 35), 'humidity': (60, 85), 'ph': (6.0, 7.5),
                'rainfall': (100, 250), 'organic_carbon': (0.6, 2.5)
            }
        }
        
        # Generate samples for each crop
        samples_per_crop = n_samples // len(crop_params)
        
        for crop, params in crop_params.items():
            for _ in range(samples_per_crop):
                sample = {
                    'nitrogen': np.random.uniform(*params['nitrogen']),
                    'phosphorus': np.random.uniform(*params['phosphorus']),
                    'potassium': np.random.uniform(*params['potassium']),
                    'temperature': np.random.uniform(*params['temperature']),
                    'humidity': np.random.uniform(*params['humidity']),
                    'ph': np.random.uniform(*params['ph']),
                    'rainfall': np.random.uniform(*params['rainfall']),
                    'organic_carbon': np.random.uniform(*params['organic_carbon']),
                    'electrical_conductivity': np.random.uniform(0.1, 2.0),
                    'farm_size': np.random.uniform(1, 50),  # acres
                    'irrigation_available': np.random.choice([0, 1]),
                    'crop': crop
                }
                data.append(sample)
        
        # Add samples for other crops with general ranges
        other_crops = [c for c in self.crop_labels if c not in crop_params]
        for crop in other_crops[:n_samples // 10]:
            sample = {
                'nitrogen': np.random.uniform(30, 120),
                'phosphorus': np.random.uniform(15, 60),
                'potassium': np.random.uniform(20, 80),
                'temperature': np.random.uniform(15, 35),
                'humidity': np.random.uniform(40, 85),
                'ph': np.random.uniform(5.0, 8.0),
                'rainfall': np.random.uniform(30, 300),
                'organic_carbon': np.random.uniform(0.3, 2.5),
                'electrical_conductivity': np.random.uniform(0.1, 2.0),
                'farm_size': np.random.uniform(1, 50),
                'irrigation_available': np.random.choice([0, 1]),
                'crop': crop
            }
            data.append(sample)
        
        df = pd.DataFrame(data)
        return df
    
    def prepare_data(self, df):
        """Prepare data for training"""
        # Select features
        X = df[self.feature_names].copy()
        y = df['crop'].copy()
        
        # Handle missing values
        X = X.fillna(X.mean())
        
        # Filter out crops with too few samples (need at least 2 for train/test split)
        crop_counts = y.value_counts()
        valid_crops = crop_counts[crop_counts >= 2].index
        mask = y.isin(valid_crops)
        X = X[mask]
        y = y[mask]
        
        print(f"\nFiltered to {len(valid_crops)} crops with sufficient samples")
        print(f"Total samples: {len(X)}")
        
        # Encode labels
        y_encoded = self.label_encoder.fit_transform(y)
        
        # Split data (use stratify only if all classes have enough samples)
        try:
            X_train, X_test, y_train, y_test = train_test_split(
                X, y_encoded, test_size=0.2, random_state=42, stratify=y_encoded
            )
        except ValueError:
            # If stratification fails, split without it
            print("Warning: Stratified split failed, using regular split")
            X_train, X_test, y_train, y_test = train_test_split(
                X, y_encoded, test_size=0.2, random_state=42
            )
        
        # Scale features
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        return X_train, X_test, X_train_scaled, X_test_scaled, y_train, y_test
    
    def train_random_forest(self, X_train, y_train):
        """Train Random Forest model (as per PDF Module 1)"""
        print("\n=== Training Random Forest Model ===")
        rf_model = RandomForestClassifier(
            n_estimators=200,
            max_depth=20,
            min_samples_split=5,
            min_samples_leaf=2,
            random_state=42,
            n_jobs=-1
        )
        rf_model.fit(X_train, y_train)
        
        # Cross-validation score
        cv_scores = cross_val_score(rf_model, X_train, y_train, cv=5)
        print(f"Cross-validation accuracy: {cv_scores.mean():.4f} (+/- {cv_scores.std() * 2:.4f})")
        
        self.models['random_forest'] = rf_model
        return rf_model
    
    def train_xgboost(self, X_train, y_train):
        """Train XGBoost model (as per PDF Module 1)"""
        print("\n=== Training XGBoost Model ===")
        xgb_model = xgb.XGBClassifier(
            n_estimators=200,
            max_depth=10,
            learning_rate=0.1,
            subsample=0.8,
            colsample_bytree=0.8,
            random_state=42,
            n_jobs=-1
        )
        xgb_model.fit(X_train, y_train)
        
        # Cross-validation score
        cv_scores = cross_val_score(xgb_model, X_train, y_train, cv=5)
        print(f"Cross-validation accuracy: {cv_scores.mean():.4f} (+/- {cv_scores.std() * 2:.4f})")
        
        self.models['xgboost'] = xgb_model
        return xgb_model
    
    def train_neural_network(self, X_train_scaled, y_train):
        """Train Neural Network model (as per PDF Module 1)"""
        print("\n=== Training Neural Network Model ===")
        nn_model = MLPClassifier(
            hidden_layer_sizes=(128, 64, 32),
            activation='relu',
            solver='adam',
            alpha=0.001,
            batch_size=32,
            learning_rate='adaptive',
            max_iter=500,
            random_state=42,
            early_stopping=True,
            validation_fraction=0.1
        )
        nn_model.fit(X_train_scaled, y_train)
        
        # Cross-validation score
        cv_scores = cross_val_score(nn_model, X_train_scaled, y_train, cv=5)
        print(f"Cross-validation accuracy: {cv_scores.mean():.4f} (+/- {cv_scores.std() * 2:.4f})")
        
        self.models['neural_network'] = nn_model
        return nn_model
    
    def evaluate_models(self, X_test, X_test_scaled, y_test):
        """Evaluate all trained models"""
        print("\n=== Model Evaluation ===")
        results = {}
        
        for name, model in self.models.items():
            if name == 'neural_network':
                X_eval = X_test_scaled
            else:
                X_eval = X_test
            
            y_pred = model.predict(X_eval)
            accuracy = accuracy_score(y_test, y_pred)
            results[name] = accuracy
            
            print(f"\n{name.upper()} Accuracy: {accuracy:.4f}")
            print(f"\nClassification Report:")
            print(classification_report(
                y_test, y_pred,
                target_names=self.label_encoder.classes_
            ))
        
        return results
    
    def create_ensemble_model(self, X_test, X_test_scaled, y_test):
        """
        Create ensemble model (weighted combination as per PDF)
        Uses voting based on performance
        """
        print("\n=== Creating Ensemble Model ===")
        
        # Get predictions from all models
        predictions = []
        weights = []
        
        for name, model in self.models.items():
            if name == 'neural_network':
                pred = model.predict_proba(X_test_scaled)
            else:
                pred = model.predict_proba(X_test)
            
            # Weight by accuracy (will be calculated after evaluation)
            predictions.append(pred)
            weights.append(1.0)  # Equal weights initially
        
        # Weighted voting
        ensemble_pred = np.average(predictions, axis=0, weights=weights)
        ensemble_pred_class = np.argmax(ensemble_pred, axis=1)
        
        accuracy = accuracy_score(y_test, ensemble_pred_class)
        print(f"Ensemble Model Accuracy: {accuracy:.4f}")
        
        # Save ensemble as the main model
        self.models['ensemble'] = {
            'models': self.models,
            'scaler': self.scaler,
            'label_encoder': self.label_encoder,
            'weights': weights
        }
        
        return accuracy
    
    def save_models(self, output_dir='ml_models'):
        """Save trained models"""
        os.makedirs(output_dir, exist_ok=True)
        
        # Save the best model (XGBoost typically performs best)
        best_model = self.models.get('xgboost') or self.models.get('random_forest')
        if best_model:
            model_path = os.path.join(output_dir, 'crop_recommendation_model.pkl')
            with open(model_path, 'wb') as f:
                pickle.dump({
                    'model': best_model,
                    'scaler': self.scaler,
                    'label_encoder': self.label_encoder,
                    'feature_names': self.feature_names,
                    'crop_labels': self.crop_labels
                }, f)
            print(f"\n✓ Model saved to {model_path}")
        
        # Save all models
        all_models_path = os.path.join(output_dir, 'all_models.pkl')
        with open(all_models_path, 'wb') as f:
            pickle.dump({
                'models': self.models,
                'scaler': self.scaler,
                'label_encoder': self.label_encoder,
                'feature_names': self.feature_names,
                'crop_labels': self.crop_labels
            }, f)
        print(f"✓ All models saved to {all_models_path}")


def main():
    """Main training function"""
    print("=" * 60)
    print("Crop Recommendation Model Training")
    print("Based on Agricultural Income Optimization System PDF")
    print("=" * 60)
    
    trainer = CropRecommendationTrainer()
    
    # Load or generate data
    # For real data, provide path to CSV file with actual agricultural data
    data_path = None  # Set to path of your CSV file if available
    df = trainer.load_or_generate_data(data_path)
    
    print(f"\nDataset shape: {df.shape}")
    print(f"Crops: {df['crop'].nunique()}")
    print(f"\nCrop distribution:")
    print(df['crop'].value_counts())
    
    # Prepare data
    X_train, X_test, X_train_scaled, X_test_scaled, y_train, y_test = trainer.prepare_data(df)
    
    print(f"\nTraining set: {X_train.shape[0]} samples")
    print(f"Test set: {X_test.shape[0]} samples")
    
    # Train models
    trainer.train_random_forest(X_train, y_train)
    trainer.train_xgboost(X_train, y_train)
    trainer.train_neural_network(X_train_scaled, y_train)
    
    # Evaluate
    results = trainer.evaluate_models(X_test, X_test_scaled, y_test)
    
    # Create ensemble
    trainer.create_ensemble_model(X_test, X_test_scaled, y_test)
    
    # Save models
    trainer.save_models()
    
    print("\n" + "=" * 60)
    print("Training completed successfully!")
    print("=" * 60)
    print("\nNOTE: For production use, train on real datasets from:")
    print("  - ICAR: icar.org.in")
    print("  - IMD: imdpune.gov.in")
    print("  - AGMARKNET: agmarknet.gov.in")
    print("=" * 60)


if __name__ == "__main__":
    main()

