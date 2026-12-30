# How to Get Disease Detection Dataset

## Current Status

❌ The zip file at `C:\Users\krush\Downloads\agri.zip` contains project files, not disease images.

## ✅ Solution: Download PlantVillage Dataset

### Step 1: Download from Kaggle

1. **Visit**: https://www.kaggle.com/datasets/abdallahalidev/plantvillage-dataset
2. **Sign up/Login** to Kaggle (free)
3. **Click "Download"** button
4. **Save the zip file** to: `C:\Users\krush\Downloads\plantvillage_dataset.zip`

### Step 2: Update Training Script

Edit `backend_api/train_disease_model.py`:
```python
DEFAULT_DATASET_ZIP = r"C:\Users\krush\Downloads\plantvillage_dataset.zip"
```

### Step 3: Run Training

```bash
cd backend_api
python train_disease_model.py
```

## 📦 What You'll Get

- **54,306 real disease images**
- **38 disease classes** (Tomato, Potato, Pepper, etc.)
- **Properly organized** by disease type
- **Ready for training**

## 🎯 Alternative: Use Your Own Dataset

If you have disease images:

1. **Organize by disease class**:
   ```
   my_dataset/
   ├── rice_blast/
   │   ├── img1.jpg
   │   ├── img2.jpg
   │   └── ...
   ├── rice_healthy/
   │   ├── img1.jpg
   │   └── ...
   └── ...
   ```

2. **Zip the folder**:
   ```
   my_dataset.zip
   └── my_dataset/
       ├── rice_blast/
       └── ...
   ```

3. **Update path** in training script

4. **Run training**

## ⚡ Quick Start (After Downloading Dataset)

Once you have the PlantVillage dataset:

```bash
cd backend_api
# Update DEFAULT_DATASET_ZIP in train_disease_model.py first
python train_disease_model.py
```

The system will:
- ✅ Extract dataset automatically
- ✅ Find disease class folders
- ✅ Train ML model
- ✅ Save trained model

## 📝 Note

The current `agri.zip` file is the project itself, not a disease dataset. You need a separate zip file with disease images organized by class.


