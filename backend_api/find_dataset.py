"""
Find PlantVillage Dataset
Helps locate the correct dataset file
"""
import os
from pathlib import Path

def find_dataset_files():
    """Search for potential dataset files"""
    downloads_dir = Path(r"C:\Users\krush\Downloads")
    
    print("="*80)
    print("Searching for PlantVillage Dataset")
    print("="*80)
    
    # Look for zip files that might be the dataset
    potential_datasets = []
    
    if downloads_dir.exists():
        print(f"\nSearching in: {downloads_dir}")
        
        # Look for zip files
        zip_files = list(downloads_dir.glob("*.zip"))
        print(f"\nFound {len(zip_files)} zip files:")
        
        for zip_file in zip_files:
            size_mb = zip_file.stat().st_size / (1024 * 1024)
            print(f"\n  {zip_file.name}")
            print(f"    Size: {size_mb:.2f} MB")
            print(f"    Path: {zip_file}")
            
            # PlantVillage dataset is typically 800MB - 2GB
            if size_mb > 100:  # Likely a dataset
                potential_datasets.append(zip_file)
                print(f"    ✓ Likely dataset (size > 100MB)")
            elif "plant" in zip_file.name.lower() or "village" in zip_file.name.lower():
                potential_datasets.append(zip_file)
                print(f"    ✓ Matches name pattern")
            elif "disease" in zip_file.name.lower():
                potential_datasets.append(zip_file)
                print(f"    ✓ Matches name pattern")
    
    print("\n" + "="*80)
    print("Recommendations")
    print("="*80)
    
    if potential_datasets:
        print("\n✓ Found potential dataset files:")
        for ds in potential_datasets:
            print(f"  - {ds.name} ({ds.stat().st_size / (1024*1024):.2f} MB)")
        print("\nUpdate train_disease_model.py with one of these paths:")
        for ds in potential_datasets:
            print(f'  DEFAULT_DATASET_ZIP = r"{ds}"')
    else:
        print("\n✗ No large dataset files found in Downloads folder")
        print("\nPlease download PlantVillage dataset from Kaggle:")
        print("  https://www.kaggle.com/datasets/abdallahalidev/plantvillage-dataset")
        print("\nExpected file size: 800MB - 2GB")
        print("Expected file name: plantvillage-dataset.zip or similar")
    
    # Check current agri.zip
    agri_zip = downloads_dir / "agri.zip"
    if agri_zip.exists():
        size_mb = agri_zip.stat().st_size / (1024 * 1024)
        print(f"\nCurrent agri.zip: {size_mb:.2f} MB")
        if size_mb < 1:
            print("  ⚠ This is too small to be a disease dataset")
            print("  This appears to be project files, not disease images")

if __name__ == "__main__":
    find_dataset_files()


