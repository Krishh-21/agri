"""
Train Disease Detection Model using Real Plant Disease Datasets
Uses PlantVillage dataset and other real agricultural disease datasets
Supports continuing training on existing model
"""
import os
import sys
import numpy as np
import pandas as pd
from pathlib import Path
import zipfile
import shutil
import warnings
warnings.filterwarnings('ignore')

try:
    import tensorflow as tf
    from tensorflow import keras
    from tensorflow.keras.applications import EfficientNetB0, ResNet50
    from tensorflow.keras.preprocessing.image import ImageDataGenerator
    from tensorflow.keras.callbacks import ModelCheckpoint, EarlyStopping, ReduceLROnPlateau
    from tensorflow.keras.optimizers import Adam
    TENSORFLOW_AVAILABLE = True
except ImportError:
    TENSORFLOW_AVAILABLE = False
    print("TensorFlow not available. Install with: pip install tensorflow")
    sys.exit(1)


class DiseaseDetectionTrainer:
    """Train disease detection model using real datasets"""
    
    def __init__(self, dataset_path=None, continue_training=True):
        self.model = None
        self.input_size = (224, 224)
        self.batch_size = 32
        self.epochs = 50
        # Use absolute path for model (relative to script location)
        script_dir = os.path.dirname(os.path.abspath(__file__))
        parent_dir = os.path.dirname(script_dir)
        self.model_path = os.path.join(script_dir, "disease_detection_model.h5")
        self.data_dir = os.path.join(script_dir, "disease_data")
        self.dataset_path = dataset_path
        self.continue_training = continue_training
        
    def extract_dataset_from_zip(self, zip_path, extract_to=None):
        """Extract dataset from zip file"""
        if extract_to is None:
            extract_to = self.data_dir
        
        print(f"\nExtracting dataset from: {zip_path}")
        print(f"Extracting to: {extract_to}")
        
        try:
            os.makedirs(extract_to, exist_ok=True)
            
            with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                # List contents
                file_list = zip_ref.namelist()
                print(f"Found {len(file_list)} files in zip")
                
                # Extract all files
                zip_ref.extractall(extract_to)
                print(f"✓ Dataset extracted successfully")
                
                # Find the actual dataset directory
                extracted_dirs = [d for d in os.listdir(extract_to) 
                                if os.path.isdir(os.path.join(extract_to, d))]
                
                # Look for PlantVillage or similar dataset structure
                for dir_name in extracted_dirs:
                    dir_path = os.path.join(extract_to, dir_name)
                    # Check if it contains disease class folders
                    subdirs = [d for d in os.listdir(dir_path) 
                             if os.path.isdir(os.path.join(dir_path, d))]
                    if len(subdirs) > 5:  # Likely dataset directory
                        print(f"Found dataset directory: {dir_path}")
                        return dir_path
                
                return extract_to
                
        except Exception as e:
            print(f"Error extracting dataset: {e}")
            return None
    
    def download_plantvillage_dataset(self):
        """
        Instructions for downloading PlantVillage dataset
        The PlantVillage dataset is available at:
        https://www.kaggle.com/datasets/abdallahalidev/plantvillage-dataset
        Or: https://github.com/spMohanty/PlantVillage-Dataset
        
        This function provides instructions and checks if data exists
        """
        print("=" * 80)
        print("PlantVillage Dataset Download Instructions")
        print("=" * 80)
        print("\n1. Download from Kaggle:")
        print("   https://www.kaggle.com/datasets/abdallahalidev/plantvillage-dataset")
        print("   Extract to: ml_models/disease_data/PlantVillage")
        print("\n2. Or download from GitHub:")
        print("   https://github.com/spMohanty/PlantVillage-Dataset")
        print("   Extract to: ml_models/disease_data/PlantVillage")
        print("\n3. Dataset Structure:")
        print("   disease_data/PlantVillage/")
        print("   ├── Tomato___Bacterial_spot/")
        print("   ├── Tomato___Early_blight/")
        print("   ├── Tomato___Late_blight/")
        print("   ├── Potato___Early_blight/")
        print("   ├── Potato___Late_blight/")
        print("   └── ... (38 classes total)")
        print("\n4. Alternative: Use smaller crop-specific datasets")
        print("   - Rice disease dataset")
        print("   - Wheat disease dataset")
        print("   - Custom collected field images")
        print("=" * 80)
        
        # Check if data exists
        plantvillage_path = Path(self.data_dir) / "PlantVillage"
        if plantvillage_path.exists():
            print(f"\n✓ Found dataset at: {plantvillage_path}")
            return True
        else:
            print(f"\n✗ Dataset not found at: {plantvillage_path}")
            print("Please download the dataset following the instructions above.")
            return False
    
    def prepare_data_generators(self, data_dir: str):
        """Prepare data generators for training and validation"""
        # Data augmentation for training
        train_datagen = ImageDataGenerator(
            rescale=1./255,
            rotation_range=20,
            width_shift_range=0.2,
            height_shift_range=0.2,
            shear_range=0.2,
            zoom_range=0.2,
            horizontal_flip=True,
            fill_mode='nearest',
            validation_split=0.2  # 80% train, 20% validation
        )
        
        # Validation data (no augmentation)
        val_datagen = ImageDataGenerator(
            rescale=1./255,
            validation_split=0.2
        )
        
        # Training generator
        train_generator = train_datagen.flow_from_directory(
            data_dir,
            target_size=self.input_size,
            batch_size=self.batch_size,
            class_mode='categorical',
            subset='training',
            shuffle=True
        )
        
        # Validation generator
        val_generator = val_datagen.flow_from_directory(
            data_dir,
            target_size=self.input_size,
            batch_size=self.batch_size,
            class_mode='categorical',
            subset='validation',
            shuffle=False
        )
        
        return train_generator, val_generator
    
    def load_existing_model(self):
        """Load existing trained model if available"""
        if os.path.exists(self.model_path):
            try:
                print(f"\n✓ Loading existing model from: {self.model_path}")
                model = keras.models.load_model(self.model_path)
                print(f"  Model loaded successfully")
                return model
            except Exception as e:
                print(f"  Error loading model: {e}")
                print(f"  Will create new model")
                return None
        return None
    
    def create_model(self, num_classes: int):
        """Create transfer learning model using EfficientNet or load existing"""
        # Try to load existing model first
        if self.continue_training:
            existing_model = self.load_existing_model()
            if existing_model is not None:
                print(f"\n✓ Using existing model for continued training")
                # Check if output layer matches
                last_layer_units = existing_model.layers[-1].output_shape[-1]
                if last_layer_units == num_classes:
                    print(f"  Model output matches dataset classes ({num_classes})")
                    # Recompile for continued training
                    existing_model.compile(
                        optimizer=Adam(learning_rate=0.0001),  # Lower LR for fine-tuning
                        loss='categorical_crossentropy',
                        metrics=['accuracy', tf.keras.metrics.TopKCategoricalAccuracy(k=3, name='top_3_accuracy')]
                    )
                    return existing_model
                else:
                    print(f"  Model has {last_layer_units} classes, dataset has {num_classes}")
                    print(f"  Will create new model with correct number of classes")
        
        # Create new model
        print(f"\nCreating new model with {num_classes} classes")
        # Use EfficientNetB0 as base (pre-trained on ImageNet)
        base_model = EfficientNetB0(
            weights='imagenet',
            include_top=False,
            input_shape=(*self.input_size, 3)
        )
        
        # Freeze base model initially
        base_model.trainable = False
        
        # Build model
        inputs = keras.Input(shape=(*self.input_size, 3))
        x = base_model(inputs, training=False)
        x = keras.layers.GlobalAveragePooling2D()(x)
        x = keras.layers.Dropout(0.3)(x)
        x = keras.layers.Dense(512, activation='relu')(x)
        x = keras.layers.Dropout(0.3)(x)
        x = keras.layers.Dense(256, activation='relu')(x)
        x = keras.layers.Dropout(0.2)(x)
        outputs = keras.layers.Dense(num_classes, activation='softmax')(x)
        
        model = keras.Model(inputs, outputs)
        
        # Compile model
        initial_lr = 0.0001 if self.continue_training else 0.001
        model.compile(
            optimizer=Adam(learning_rate=initial_lr),
            loss='categorical_crossentropy',
            metrics=['accuracy', tf.keras.metrics.TopKCategoricalAccuracy(k=3, name='top_3_accuracy')]
        )
        
        return model
    
    def train(self, data_dir: str = None):
        """Train the disease detection model"""
        # Handle zip file dataset
        if self.dataset_path and self.dataset_path.endswith('.zip'):
            print(f"\nDataset provided as zip file: {self.dataset_path}")
            if not os.path.exists(self.dataset_path):
                print(f"✗ Zip file not found: {self.dataset_path}")
                return
            
            # Extract dataset
            extracted_path = self.extract_dataset_from_zip(self.dataset_path)
            if extracted_path:
                data_dir = extracted_path
            else:
                print("✗ Failed to extract dataset")
                return
        elif data_dir is None:
            data_dir = self.data_dir
        
        # Check if dataset exists
        if not os.path.exists(data_dir):
            print(f"Data directory not found: {data_dir}")
            print("\nPlease provide dataset path or download the PlantVillage dataset.")
            if self.dataset_path:
                print(f"Expected dataset at: {self.dataset_path}")
            else:
                self.download_plantvillage_dataset()
            return
        
        print("=" * 80)
        print("Training Disease Detection Model")
        print("=" * 80)
        
        # Prepare data generators
        print("\n1. Preparing data generators...")
        train_gen, val_gen = self.prepare_data_generators(data_dir)
        
        num_classes = len(train_gen.class_indices)
        print(f"   Found {num_classes} disease classes")
        print(f"   Training samples: {train_gen.samples}")
        print(f"   Validation samples: {val_gen.samples}")
        
        # Create model
        print("\n2. Creating model...")
        self.model = self.create_model(num_classes)
        print(f"   Model created with {num_classes} output classes")
        
        # Callbacks
        callbacks = [
            ModelCheckpoint(
                self.model_path,
                monitor='val_accuracy',
                save_best_only=True,
                verbose=1
            ),
            EarlyStopping(
                monitor='val_accuracy',
                patience=10,
                restore_best_weights=True,
                verbose=1
            ),
            ReduceLROnPlateau(
                monitor='val_loss',
                factor=0.5,
                patience=5,
                min_lr=1e-7,
                verbose=1
            )
        ]
        
        # Train model
        print("\n3. Training model...")
        print(f"   Epochs: {self.epochs}")
        print(f"   Batch size: {self.batch_size}")
        
        history = self.model.fit(
            train_gen,
            epochs=self.epochs,
            validation_data=val_gen,
            callbacks=callbacks,
            verbose=1
        )
        
        # Fine-tuning (unfreeze some layers) - only if not continuing training
        if not self.continue_training or not os.path.exists(self.model_path):
            print("\n4. Fine-tuning model...")
            # Find EfficientNet base model layer
            base_model = None
            for layer in self.model.layers:
                if 'efficientnet' in layer.name.lower() or isinstance(layer, keras.Model):
                    base_model = layer
                    break
            
            if base_model:
                base_model.trainable = True
                
                # Freeze early layers, unfreeze later layers
                for layer in base_model.layers[:-30]:
                    layer.trainable = False
                
                # Recompile with lower learning rate
                self.model.compile(
                    optimizer=Adam(learning_rate=0.0001),
                    loss='categorical_crossentropy',
                    metrics=['accuracy', tf.keras.metrics.TopKCategoricalAccuracy(k=3, name='top_3_accuracy')]
                )
                
                # Continue training
                print(f"  Fine-tuning for additional 20 epochs...")
                history_finetune = self.model.fit(
                    train_gen,
                    epochs=self.epochs + 20,
                    validation_data=val_gen,
                    callbacks=callbacks,
                    verbose=1,
                    initial_epoch=self.epochs
                )
            else:
                print("  Could not find base model for fine-tuning")
        
        # Save final model
        self.model.save(self.model_path)
        print(f"\n✓ Model saved to: {self.model_path}")
        
        # Print results
        final_train_acc = history.history['accuracy'][-1]
        final_val_acc = history.history['val_accuracy'][-1]
        print(f"\nFinal Training Accuracy: {final_train_acc:.4f}")
        print(f"Final Validation Accuracy: {final_val_acc:.4f}")
        
        return history
    
    def evaluate(self, test_dir: str = None):
        """Evaluate the trained model"""
        if self.model is None:
            if os.path.exists(self.model_path):
                self.model = keras.models.load_model(self.model_path)
            else:
                print("Model not found. Please train the model first.")
                return
        
        if test_dir is None:
            test_dir = self.data_dir
        
        test_datagen = ImageDataGenerator(rescale=1./255)
        test_generator = test_datagen.flow_from_directory(
            test_dir,
            target_size=self.input_size,
            batch_size=self.batch_size,
            class_mode='categorical',
            shuffle=False
        )
        
        results = self.model.evaluate(test_generator, verbose=1)
        print(f"Test Loss: {results[0]:.4f}")
        print(f"Test Accuracy: {results[1]:.4f}")


def main():
    """Main training function"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Train disease detection model')
    parser.add_argument('--dataset', type=str, 
                       default=r"C:\Users\krush\Downloads\agri.zip",
                       help='Path to dataset zip file or directory')
    parser.add_argument('--continue-training', action='store_true', default=True,
                       help='Continue training on existing model if available')
    parser.add_argument('--epochs', type=int, default=50,
                       help='Number of training epochs')
    
    args = parser.parse_args()
    
    # Create trainer
    trainer = DiseaseDetectionTrainer(
        dataset_path=args.dataset,
        continue_training=args.continue_training
    )
    trainer.epochs = args.epochs
    
    print("=" * 80)
    print("Disease Detection Model Training")
    print("=" * 80)
    print(f"Dataset: {args.dataset}")
    print(f"Continue Training: {args.continue_training}")
    print(f"Epochs: {args.epochs}")
    print("=" * 80)
    
    # Train model
    trainer.train()
    
    # Evaluate
    if trainer.model:
        print("\n" + "=" * 80)
        print("Evaluating Model")
        print("=" * 80)
        # Use the data directory that was used for training
        trainer.evaluate(trainer.data_dir)


if __name__ == "__main__":
    main()

