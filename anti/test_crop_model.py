import sys
import os
sys.path.append('backend/models')

from crop_recommendation import CropRecommendationModel
import pandas as pd
from sklearn.model_selection import train_test_split

print("Testing crop recommendation model with new data...")
model = CropRecommendationModel()
X, y = model.load_data('backend/data/processed/crop_processed.csv')
print(f"Data loaded: X shape {X.shape}, y shape {y.shape}")

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
print(f"Train size: {X_train.shape}, Test size: {X_test.shape}")

X_train_scaled, X_test_scaled = model.preprocess(X_train, X_test)
print("Training model...")
model.train(X_train_scaled, y_train, X_test_scaled, y_test)
print("Evaluating...")
acc, f1 = model.evaluate(X_test_scaled, y_test)

# Save model
model.save_model()
print("Model saved.")