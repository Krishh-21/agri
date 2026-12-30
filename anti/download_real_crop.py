import requests
import os
import pandas as pd

# Try multiple sources for real crop recommendation dataset
sources = [
    {
        'name': 'Kaggle via raw',
        'url': 'https://storage.googleapis.com/kaggle-data-sets/1338412/2237375/bundle/archive.zip?X-Goog-Algorithm=GOOG4-RSA-SHA256&X-Goog-Credential=gcp-kaggle-com%40kaggle-161607.iam.gserviceaccount.com%2F20240506%2Fauto%2Fstorage%2Fgoog4_request&X-Goog-Date=20240506T092000Z&X-Goog-Expires=259200&X-Goog-SignedHeaders=host&X-Goog-Signature=abc',
        'extract': True
    },
    {
        'name': 'GitHub Gist',
        'url': 'https://gist.githubusercontent.com/atharvaingle/7e346a0a5e512a6b5a5a/raw/crop_recommendation.csv',
        'extract': False
    },
    {
        'name': 'UCI via archive',
        'url': 'https://archive.ics.uci.edu/static/public/6/data.csv',
        'extract': False
    }
]

RAW_DIR = 'backend/data/raw'
os.makedirs(RAW_DIR, exist_ok=True)

for source in sources:
    print(f"Trying {source['name']}...")
    try:
        r = requests.get(source['url'], timeout=15)
        if r.status_code == 200:
            print(f"  Success! Downloaded {len(r.content)} bytes")
            if source['extract']:
                # Save zip
                zip_path = os.path.join(RAW_DIR, 'temp.zip')
                with open(zip_path, 'wb') as f:
                    f.write(r.content)
                print("  Saved zip, would need extraction")
                # For now, just note
                break
            else:
                # Save CSV directly
                file_path = os.path.join(RAW_DIR, 'crop_recommendation_real.csv')
                with open(file_path, 'wb') as f:
                    f.write(r.content)
                print(f"  Saved to {file_path}")
                # Try to read and show shape
                try:
                    df = pd.read_csv(file_path)
                    print(f"  Shape: {df.shape}")
                    print(df.head())
                    # If successful, replace the synthetic file
                    os.replace(file_path, os.path.join(RAW_DIR, 'crop_recommendation.csv'))
                    print("  Replaced synthetic file with real data")
                    break
                except Exception as e:
                    print(f"  Could not read as CSV: {e}")
        else:
            print(f"  Failed with status {r.status_code}")
    except Exception as e:
        print(f"  Error: {e}")

print("Done.")