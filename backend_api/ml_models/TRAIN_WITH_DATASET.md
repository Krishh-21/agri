# Training Disease Detection Model with Your Dataset

## Quick Start

### Using the Provided Dataset Zip File

```bash
cd backend_api
python ml_models/train_disease_detection.py --dataset "C:\Users\krush\Downloads\agri.zip"
```

### Continue Training on Existing Model

The script automatically:
- ✅ Loads existing model if available (`ml_models/disease_detection_model.h5`)
- ✅ Continues training on top of it
- ✅ Extracts dataset from zip file automatically
- ✅ Preserves learned features from previous training

### Command Line Options

```bash
# Basic training with zip file
python ml_models/train_disease_detection.py --dataset "C:\Users\krush\Downloads\agri.zip"

# Specify number of epochs
python ml_models/train_disease_detection.py --dataset "C:\Users\krush\Downloads\agri.zip" --epochs 100

# Train from scratch (don't continue existing model)
python ml_models/train_disease_detection.py --dataset "C:\Users\krush\Downloads\agri.zip" --no-continue-training

# Use extracted dataset directory
python ml_models/train_disease_detection.py --dataset "ml_models/disease_data/PlantVillage"
```

## How It Works

1. **Extracts Dataset**: Automatically extracts zip file to `ml_models/disease_data/`
2. **Loads Existing Model**: If `disease_detection_model.h5` exists, loads it
3. **Continues Training**: Trains on new dataset while preserving previous knowledge
4. **Saves Model**: Saves improved model to same location

## Dataset Structure Expected

The zip file should contain disease class folders:

```
agri.zip
└── PlantVillage/  (or similar)
    ├── Tomato___Bacterial_spot/
    ├── Tomato___Early_blight/
    ├── Tomato___Late_blight/
    ├── Potato___Early_blight/
    ├── Potato___Late_blight/
    └── ... (more disease classes)
```

Each folder should contain images of that disease class.

## Training Process

1. **Data Extraction**: Extracts zip to temporary directory
2. **Data Preparation**: Creates train/validation split (80/20)
3. **Model Loading**: Loads existing model or creates new one
4. **Training**: Trains with data augmentation
5. **Fine-tuning**: Unfreezes top layers for better accuracy
6. **Saving**: Saves best model based on validation accuracy

## Output

- **Model**: `ml_models/disease_detection_model.h5`
- **Training Logs**: Console output with accuracy metrics
- **Best Model**: Automatically saved when validation accuracy improves

## Notes

- Existing model is preserved and improved
- Training continues from where it left off
- Lower learning rate used for continued training (0.0001)
- Model automatically adapts to new dataset classes


