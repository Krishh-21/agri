# Disease Detection ML Model Setup Guide

## Overview
This system uses a real ML model trained on actual plant disease datasets (PlantVillage dataset) for accurate disease detection.

## Dataset Requirements

### Option 1: PlantVillage Dataset (Recommended)
The PlantVillage dataset contains **54,306 images** of 38 plant disease classes.

**Download Instructions:**
1. **From Kaggle** (Recommended):
   - Visit: https://www.kaggle.com/datasets/abdallahalidev/plantvillage-dataset
   - Download the dataset
   - Extract to: `backend_api/ml_models/disease_data/PlantVillage/`

2. **From GitHub**:
   - Visit: https://github.com/spMohanty/PlantVillage-Dataset
   - Clone or download
   - Extract to: `backend_api/ml_models/disease_data/PlantVillage/`

**Dataset Structure:**
```
disease_data/PlantVillage/
├── Tomato___Bacterial_spot/
├── Tomato___Early_blight/
├── Tomato___Late_blight/
├── Tomato___Leaf_Mold/
├── Tomato___Septoria_leaf_spot/
├── Tomato___Spider_mites/
├── Tomato___Target_Spot/
├── Tomato___Tomato_Yellow_Leaf_Curl_Virus/
├── Tomato___Tomato_mosaic_virus/
├── Tomato___healthy/
├── Potato___Early_blight/
├── Potato___Late_blight/
├── Potato___healthy/
├── Pepper___Bacterial_spot/
├── Pepper___healthy/
└── ... (38 classes total)
```

### Option 2: Crop-Specific Datasets
You can also use smaller, crop-specific datasets:
- Rice disease datasets
- Wheat disease datasets
- Custom field-collected images

## Installation

### Required Packages
```bash
pip install tensorflow pillow numpy
```

For GPU support (optional, faster training):
```bash
pip install tensorflow-gpu
```

## Training the Model

### Step 1: Download Dataset
Follow the instructions above to download the PlantVillage dataset.

### Step 2: Train Model
```bash
cd backend_api
python ml_models/train_disease_detection.py
```

### Training Process
1. **Data Preparation**: Loads and augments images
2. **Model Creation**: Uses EfficientNetB0 (transfer learning)
3. **Training**: Trains for 50 epochs with validation
4. **Fine-tuning**: Unfreezes top layers for better accuracy
5. **Saving**: Saves best model to `ml_models/disease_detection_model.h5`

### Expected Training Time
- **CPU**: ~8-12 hours for full dataset
- **GPU**: ~1-2 hours for full dataset
- **Smaller dataset**: Proportionally less time

## Model Architecture

- **Base Model**: EfficientNetB0 (pre-trained on ImageNet)
- **Input Size**: 224x224 pixels
- **Output**: 38 disease classes (or custom number)
- **Transfer Learning**: Freezes base layers, trains custom head
- **Fine-tuning**: Unfreezes top layers for better accuracy

## Using the Trained Model

Once trained, the model is automatically loaded by the disease detection service:

```python
from app.services.disease_detection_service import get_disease_service

service = get_disease_service()
result = service.predict_disease(image, crop_name="tomato")
```

## API Endpoint

The model is used automatically when you call:
```
POST /api/v1/disease-detection/detect
```

## Model Performance

With PlantVillage dataset:
- **Training Accuracy**: ~95-98%
- **Validation Accuracy**: ~92-95%
- **Top-3 Accuracy**: ~98-99%

## Fallback Mode

If the model is not available:
- System uses image analysis fallback
- Still provides disease detection (lower accuracy)
- Recommends downloading and training the model

## Real Data Sources

### Recommended Datasets:
1. **PlantVillage**: https://www.kaggle.com/datasets/abdallahalidev/plantvillage-dataset
2. **Plant Pathology 2020**: https://www.kaggle.com/c/plant-pathology-2020-fgvc7
3. **Plant Pathology 2021**: https://www.kaggle.com/c/plant-pathology-2021-fgvc8
4. **Rice Disease Dataset**: Various research papers and agricultural institutes
5. **Custom Field Data**: Collect your own images from fields

### Data Collection Best Practices:
- Use high-resolution images (minimum 224x224)
- Include multiple angles and lighting conditions
- Ensure proper labeling (disease name, severity, crop type)
- Include healthy plant images for comparison
- Collect data across different growth stages

## Troubleshooting

### Model Not Found
- Train the model first using `train_disease_detection.py`
- Or download a pre-trained model if available

### Low Accuracy
- Use more training data
- Increase training epochs
- Try different base models (ResNet50, EfficientNetB3)
- Use data augmentation

### Memory Issues
- Reduce batch size
- Use smaller input image size
- Train on subset of data first

## Production Deployment

For production:
1. Train on full dataset
2. Validate on separate test set
3. Export model in optimized format
4. Use TensorFlow Serving or similar for inference
5. Monitor model performance and retrain periodically

## License

PlantVillage dataset is available under CC0 1.0 Universal (CC0 1.0) Public Domain Dedication.


