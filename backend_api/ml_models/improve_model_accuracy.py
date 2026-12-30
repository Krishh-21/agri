"""
Script to improve model accuracy with better data and feature engineering
"""
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score, GridSearchCV
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.ensemble import RandomForestClassifier, VotingClassifier
from sklearn.metrics import accuracy_score, classification_report
import xgboost as xgb
import pickle
import os

class ImprovedCropRecommendationTrainer:
    """Improved trainer with better feature engineering and real-world data handling"""
    
    def __init__(self):
        self.scaler = StandardScaler()
        self.label_encoder = LabelEncoder()
        self.models = {}
        self.feature_names = []
        self.crop_labels = []
        
    def create_enhanced_features(self, df):
        """Add engineered features for better accuracy"""
        df = df.copy()
        
        # 1. NPK Ratios (important for crop selection)
        df['np_ratio'] = df['nitrogen'] / (df['phosphorus'] + 1e-6)
        df['pk_ratio'] = df['phosphorus'] / (df['potassium'] + 1e-6)
        df['nk_ratio'] = df['nitrogen'] / (df['potassium'] + 1e-6)
        df['npk_sum'] = df['nitrogen'] + df['phosphorus'] + df['potassium']
        df['npk_balance'] = abs(df['nitrogen'] - df['phosphorus']) + abs(df['phosphorus'] - df['potassium'])
        
        # 2. Climate Indices
        df['temp_humidity_index'] = df['temperature'] * df['humidity'] / 100
        df['rainfall_temp_ratio'] = df['rainfall'] / (df['temperature'] + 1e-6)
        df['climate_score'] = (df['temperature'] / 30) * (df['humidity'] / 70) * (df['rainfall'] / 150)
        
        # 3. Soil Quality Indicators
        df['ph_category'] = pd.cut(df['ph'], bins=[0, 5.5, 6.5, 7.5, 14], labels=[0, 1, 2, 3])
        df['ph_category'] = df['ph_category'].astype(float)
        df['soil_fertility'] = (df['nitrogen'] + df['phosphorus'] + df['potassium']) / 300
        df['organic_matter_ratio'] = df['organic_carbon'] / (df['electrical_conductivity'] + 1e-6)
        
        # 4. Season Indicators (based on temperature and rainfall)
        df['season_kharif'] = ((df['temperature'] > 25) & (df['rainfall'] > 150)).astype(int)
        df['season_rabi'] = ((df['temperature'] >= 15) & (df['temperature'] <= 25) & (df['rainfall'] < 100)).astype(int)
        df['season_zaid'] = ((df['temperature'] > 30) & (df['rainfall'] < 50)).astype(int)
        
        # 5. Crop Suitability Scores (domain knowledge)
        # Rice: High rainfall, high humidity, moderate-high temperature
        df['rice_suitability'] = (
            (df['rainfall'] > 150).astype(int) * 0.3 +
            (df['humidity'] > 70).astype(int) * 0.3 +
            ((df['temperature'] >= 20) & (df['temperature'] <= 35)).astype(int) * 0.2 +
            ((df['ph'] >= 6.0) & (df['ph'] <= 7.0)).astype(int) * 0.2
        )
        
        # Wheat: Low rainfall, moderate temperature, neutral pH
        df['wheat_suitability'] = (
            (df['rainfall'] < 100).astype(int) * 0.3 +
            ((df['temperature'] >= 10) & (df['temperature'] <= 25)).astype(int) * 0.3 +
            ((df['ph'] >= 6.0) & (df['ph'] <= 7.5)).astype(int) * 0.2 +
            (df['nitrogen'] > 80).astype(int) * 0.2
        )
        
        # Cotton: High temperature, moderate rainfall
        df['cotton_suitability'] = (
            (df['temperature'] > 25).astype(int) * 0.3 +
            ((df['rainfall'] >= 70) & (df['rainfall'] <= 150)).astype(int) * 0.3 +
            ((df['ph'] >= 6.0) & (df['ph'] <= 7.5)).astype(int) * 0.2 +
            (df['humidity'] >= 60).astype(int) * 0.2
        )
        
        # Maize: Moderate conditions
        df['maize_suitability'] = (
            ((df['temperature'] >= 20) & (df['temperature'] <= 30)).astype(int) * 0.3 +
            ((df['rainfall'] >= 70) & (df['rainfall'] <= 150)).astype(int) * 0.3 +
            ((df['ph'] >= 6.0) & (df['ph'] <= 7.0)).astype(int) * 0.2 +
            (df['nitrogen'] > 60).astype(int) * 0.2
        )
        
        # Chickpea: Low nitrogen, moderate temperature, low rainfall
        df['chickpea_suitability'] = (
            (df['nitrogen'] < 50).astype(int) * 0.3 +
            ((df['temperature'] >= 15) & (df['temperature'] <= 25)).astype(int) * 0.3 +
            (df['rainfall'] < 80).astype(int) * 0.2 +
            (df['phosphorus'] > 40).astype(int) * 0.2
        )
        
        # Sugarcane: High everything
        df['sugarcane_suitability'] = (
            (df['nitrogen'] > 100).astype(int) * 0.25 +
            (df['temperature'] > 25).astype(int) * 0.25 +
            (df['rainfall'] > 150).astype(int) * 0.25 +
            (df['humidity'] > 70).astype(int) * 0.25
        )
        
        return df
    
    def generate_realistic_training_data(self, n_samples=5000):
        """Generate more realistic training data based on real-world patterns"""
        np.random.seed(42)
        data = []
        
        # More realistic crop parameters based on ICAR/IMD data
        crop_params = {
            'rice': {
                'nitrogen': (70, 120), 'phosphorus': (30, 60), 'potassium': (30, 60),
                'temperature': (22, 32), 'humidity': (70, 90), 'ph': (5.5, 7.0),
                'rainfall': (150, 300), 'organic_carbon': (0.5, 2.0)
            },
            'wheat': {
                'nitrogen': (80, 150), 'phosphorus': (40, 80), 'potassium': (40, 80),
                'temperature': (10, 25), 'humidity': (50, 70), 'ph': (6.0, 7.5),
                'rainfall': (30, 100), 'organic_carbon': (0.4, 1.5)
            },
            'maize': {
                'nitrogen': (80, 120), 'phosphorus': (40, 60), 'potassium': (40, 60),
                'temperature': (20, 30), 'humidity': (60, 80), 'ph': (6.0, 7.0),
                'rainfall': (70, 150), 'organic_carbon': (0.5, 1.8)
            },
            'cotton': {
                'nitrogen': (60, 100), 'phosphorus': (30, 50), 'potassium': (30, 50),
                'temperature': (25, 35), 'humidity': (60, 80), 'ph': (6.0, 7.5),
                'rainfall': (70, 150), 'organic_carbon': (0.3, 1.5)
            },
            'chickpea': {
                'nitrogen': (20, 50), 'phosphorus': (40, 60), 'potassium': (20, 40),
                'temperature': (15, 25), 'humidity': (40, 60), 'ph': (6.0, 7.5),
                'rainfall': (30, 80), 'organic_carbon': (0.4, 1.5)
            },
            'sugarcane': {
                'nitrogen': (120, 200), 'phosphorus': (60, 100), 'potassium': (60, 100),
                'temperature': (25, 35), 'humidity': (70, 90), 'ph': (6.0, 7.5),
                'rainfall': (150, 250), 'organic_carbon': (0.6, 2.5)
            }
        }
        
        samples_per_crop = n_samples // len(crop_params)
        
        for crop, params in crop_params.items():
            for _ in range(samples_per_crop):
                # Add some noise to make it more realistic
                sample = {
                    'nitrogen': np.random.normal(
                        np.mean(params['nitrogen']), 
                        (params['nitrogen'][1] - params['nitrogen'][0]) / 4
                    ),
                    'phosphorus': np.random.normal(
                        np.mean(params['phosphorus']),
                        (params['phosphorus'][1] - params['phosphorus'][0]) / 4
                    ),
                    'potassium': np.random.normal(
                        np.mean(params['potassium']),
                        (params['potassium'][1] - params['potassium'][0]) / 4
                    ),
                    'temperature': np.random.normal(
                        np.mean(params['temperature']),
                        (params['temperature'][1] - params['temperature'][0]) / 4
                    ),
                    'humidity': np.random.normal(
                        np.mean(params['humidity']),
                        (params['humidity'][1] - params['humidity'][0]) / 4
                    ),
                    'ph': np.random.normal(
                        np.mean(params['ph']),
                        (params['ph'][1] - params['ph'][0]) / 4
                    ),
                    'rainfall': np.random.normal(
                        np.mean(params['rainfall']),
                        (params['rainfall'][1] - params['rainfall'][0]) / 4
                    ),
                    'organic_carbon': np.random.normal(
                        np.mean(params['organic_carbon']),
                        (params['organic_carbon'][1] - params['organic_carbon'][0]) / 4
                    ),
                    'electrical_conductivity': np.random.uniform(0.1, 2.0),
                    'farm_size': np.random.uniform(1, 50),
                    'irrigation_available': np.random.choice([0, 1]),
                    'crop': crop
                }
                
                # Clip values to realistic ranges
                sample['nitrogen'] = np.clip(sample['nitrogen'], 0, 250)
                sample['phosphorus'] = np.clip(sample['phosphorus'], 0, 150)
                sample['potassium'] = np.clip(sample['potassium'], 0, 150)
                sample['temperature'] = np.clip(sample['temperature'], 5, 40)
                sample['humidity'] = np.clip(sample['humidity'], 20, 100)
                sample['ph'] = np.clip(sample['ph'], 4.0, 9.0)
                sample['rainfall'] = np.clip(sample['rainfall'], 0, 500)
                sample['organic_carbon'] = np.clip(sample['organic_carbon'], 0.1, 3.0)
                
                data.append(sample)
        
        df = pd.DataFrame(data)
        return df
    
    def prepare_data(self, df):
        """Prepare data with enhanced features"""
        # Add engineered features
        df = self.create_enhanced_features(df)
        
        # Select all features (original + engineered)
        base_features = [
            'nitrogen', 'phosphorus', 'potassium', 'temperature', 
            'humidity', 'ph', 'rainfall', 'organic_carbon',
            'electrical_conductivity', 'farm_size', 'irrigation_available'
        ]
        
        engineered_features = [
            'np_ratio', 'pk_ratio', 'nk_ratio', 'npk_sum', 'npk_balance',
            'temp_humidity_index', 'rainfall_temp_ratio', 'climate_score',
            'ph_category', 'soil_fertility', 'organic_matter_ratio',
            'season_kharif', 'season_rabi', 'season_zaid',
            'rice_suitability', 'wheat_suitability', 'cotton_suitability',
            'maize_suitability', 'chickpea_suitability', 'sugarcane_suitability'
        ]
        
        self.feature_names = base_features + engineered_features
        
        # Filter features that exist
        available_features = [f for f in self.feature_names if f in df.columns]
        X = df[available_features].copy()
        y = df['crop'].copy()
        
        # Handle missing values
        X = X.fillna(X.mean())
        
        # Filter crops with sufficient samples
        crop_counts = y.value_counts()
        valid_crops = crop_counts[crop_counts >= 10].index
        mask = y.isin(valid_crops)
        X = X[mask]
        y = y[mask]
        
        self.crop_labels = sorted(valid_crops.tolist())
        
        print(f"\nFiltered to {len(valid_crops)} crops with sufficient samples")
        print(f"Total samples: {len(X)}")
        print(f"Features used: {len(available_features)}")
        
        # Encode labels
        y_encoded = self.label_encoder.fit_transform(y)
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y_encoded, test_size=0.2, random_state=42, stratify=y_encoded
        )
        
        # Scale features
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        return X_train, X_test, X_train_scaled, X_test_scaled, y_train, y_test, available_features
    
    def train_models(self, X_train, X_test, X_train_scaled, X_test_scaled, y_train, y_test):
        """Train improved models"""
        print("\n" + "=" * 60)
        print("Training Improved Models with Enhanced Features")
        print("=" * 60)
        
        # Random Forest with hyperparameter tuning
        print("\n=== Training Random Forest ===")
        rf_params = {
            'n_estimators': [200, 300],
            'max_depth': [20, 25, 30],
            'min_samples_split': [2, 5]
        }
        rf_base = RandomForestClassifier(random_state=42, n_jobs=-1)
        rf_grid = GridSearchCV(rf_base, rf_params, cv=5, scoring='accuracy', n_jobs=-1, verbose=1)
        rf_grid.fit(X_train_scaled, y_train)
        self.models['random_forest'] = rf_grid.best_estimator_
        print(f"Best RF params: {rf_grid.best_params_}")
        print(f"RF CV accuracy: {rf_grid.best_score_:.4f}")
        
        # XGBoost with hyperparameter tuning
        print("\n=== Training XGBoost ===")
        xgb_params = {
            'n_estimators': [200, 300],
            'max_depth': [6, 8, 10],
            'learning_rate': [0.05, 0.1]
        }
        xgb_base = xgb.XGBClassifier(random_state=42, n_jobs=-1)
        xgb_grid = GridSearchCV(xgb_base, xgb_params, cv=5, scoring='accuracy', n_jobs=-1, verbose=1)
        xgb_grid.fit(X_train_scaled, y_train)
        self.models['xgboost'] = xgb_grid.best_estimator_
        print(f"Best XGB params: {xgb_grid.best_params_}")
        print(f"XGB CV accuracy: {xgb_grid.best_score_:.4f}")
        
        # Evaluate models
        print("\n=== Model Evaluation ===")
        for name, model in self.models.items():
            y_pred = model.predict(X_test_scaled)
            accuracy = accuracy_score(y_test, y_pred)
            print(f"{name.upper()} Test Accuracy: {accuracy:.4f}")
            print(f"\n{name} Classification Report:")
            print(classification_report(y_test, y_pred, target_names=self.crop_labels))
        
        # Create ensemble
        print("\n=== Creating Ensemble Model ===")
        ensemble = VotingClassifier(
            estimators=[
                ('rf', self.models['random_forest']),
                ('xgb', self.models['xgboost'])
            ],
            voting='soft',
            weights=[1, 1]
        )
        ensemble.fit(X_train_scaled, y_train)
        self.models['ensemble'] = ensemble
        
        y_pred_ensemble = ensemble.predict(X_test_scaled)
        ensemble_accuracy = accuracy_score(y_test, y_pred_ensemble)
        print(f"Ensemble Test Accuracy: {ensemble_accuracy:.4f}")
        
        return ensemble_accuracy
    
    def save_models(self, output_dir='ml_models'):
        """Save improved models"""
        os.makedirs(output_dir, exist_ok=True)
        
        # Save best model (ensemble or best performing)
        best_model = self.models.get('ensemble') or self.models.get('random_forest')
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
            print(f"\n✓ Improved model saved to {model_path}")
        
        # Save all models
        all_models_path = os.path.join(output_dir, 'all_models_improved.pkl')
        with open(all_models_path, 'wb') as f:
            pickle.dump({
                'models': self.models,
                'scaler': self.scaler,
                'label_encoder': self.label_encoder,
                'feature_names': self.feature_names,
                'crop_labels': self.crop_labels
            }, f)
        print(f"✓ All improved models saved to {all_models_path}")


def main():
    """Main training function"""
    print("=" * 60)
    print("Improved Crop Recommendation Model Training")
    print("With Enhanced Feature Engineering")
    print("=" * 60)
    
    trainer = ImprovedCropRecommendationTrainer()
    
    # Generate realistic training data
    print("\nGenerating realistic training data...")
    df = trainer.generate_realistic_training_data(n_samples=6000)
    print(f"Generated {len(df)} samples")
    
    # Prepare data with enhanced features
    X_train, X_test, X_train_scaled, X_test_scaled, y_train, y_test, features = trainer.prepare_data(df)
    
    # Train models
    accuracy = trainer.train_models(X_train, X_test, X_train_scaled, X_test_scaled, y_train, y_test)
    
    # Save models
    trainer.save_models()
    
    print("\n" + "=" * 60)
    print(f"Training completed! Final accuracy: {accuracy:.4f}")
    print("=" * 60)
    print("\nNOTE: For best results, use real datasets from:")
    print("  - ICAR: icar.org.in")
    print("  - IMD: imdpune.gov.in")
    print("  - AGMARKNET: agmarknet.gov.in")


if __name__ == "__main__":
    main()



