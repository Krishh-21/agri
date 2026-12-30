"""
Train Disease Detection Model with Dataset Zip File
Continues training on existing model if available
"""
import os
import sys
import zipfile
import shutil
from pathlib import Path

# Add ml_models to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'ml_models'))

# Default dataset path - PlantVillage dataset from Kaggle
DEFAULT_DATASET_ZIP = r"C:\Users\krush\Downloads\archive (1).zip"
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(SCRIPT_DIR, "ml_models", "disease_detection_model.h5")
EXTRACT_DIR = os.path.join(SCRIPT_DIR, "ml_models", "disease_data")

def extract_dataset(zip_path, extract_to):
    """Extract dataset from zip file"""
    print(f"\n{'='*80}")
    print("Extracting Dataset")
    print(f"{'='*80}")
    print(f"Source: {zip_path}")
    print(f"Destination: {extract_to}")
    
    if not os.path.exists(zip_path):
        print(f"\n✗ Error: Zip file not found at: {zip_path}")
        return None
    
    try:
        os.makedirs(extract_to, exist_ok=True)
        
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            file_list = zip_ref.namelist()
            print(f"\nFound {len(file_list)} files in zip")
            print("Extracting...")
            
            zip_ref.extractall(extract_to)
            print("✓ Extraction complete")
            
            # Find dataset directory
            extracted_items = os.listdir(extract_to)
            for item in extracted_items:
                item_path = os.path.join(extract_to, item)
                if os.path.isdir(item_path):
                    # Check if it looks like a dataset (has multiple subdirectories)
                    subdirs = [d for d in os.listdir(item_path) 
                             if os.path.isdir(os.path.join(item_path, d))]
                    if len(subdirs) > 3:  # Likely dataset directory
                        print(f"\n✓ Found dataset directory: {item_path}")
                        print(f"  Contains {len(subdirs)} disease classes")
                        return item_path
            
            # If no subdirectory found, return extract directory
            return extract_to
            
    except Exception as e:
        print(f"\n✗ Error extracting dataset: {e}")
        return None

def check_existing_model():
    """Check if model exists"""
    if os.path.exists(MODEL_PATH):
        print(f"\n✓ Found existing model: {MODEL_PATH}")
        print("  Will continue training on this model")
        return True
    else:
        print(f"\nℹ No existing model found at: {MODEL_PATH}")
        print("  Will create new model")
        return False

def main():
    """Main training function"""
    print("="*80)
    print("Disease Detection Model Training")
    print("="*80)
    
    # Check for existing model
    has_model = check_existing_model()
    
    # Extract dataset
    dataset_dir = extract_dataset(DEFAULT_DATASET_ZIP, EXTRACT_DIR)
    
    if not dataset_dir:
        print("\n✗ Failed to extract dataset. Please check the zip file path.")
        return
    
    # Check if TensorFlow is available
    try:
        import tensorflow as tf
        print(f"\n✓ TensorFlow version: {tf.__version__}")
    except ImportError:
        print("\n✗ TensorFlow not installed!")
        print("  Install with: pip install tensorflow")
        print("  Or: pip install -r requirements_ml.txt")
        return
    
    # Import and run training
    try:
        # Import from ml_models directory
        ml_models_path = os.path.join(SCRIPT_DIR, "ml_models")
        sys.path.insert(0, ml_models_path)
        
        from train_disease_detection import DiseaseDetectionTrainer
        
        print(f"\n{'='*80}")
        print("Starting Training")
        print(f"{'='*80}")
        
        trainer = DiseaseDetectionTrainer(
            dataset_path=DEFAULT_DATASET_ZIP,
            continue_training=has_model
        )
        
        # Train with extracted dataset (use absolute path)
        abs_dataset_dir = os.path.abspath(dataset_dir)
        trainer.train(abs_dataset_dir)
        
        print(f"\n{'='*80}")
        print("Training Complete!")
        print(f"{'='*80}")
        print(f"Model saved to: {MODEL_PATH}")
        
    except Exception as e:
        print(f"\n✗ Error during training: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()

