import requests
import sys

def test_url(url, name):
    try:
        r = requests.head(url, timeout=10)
        print(f'{name}: {r.status_code}')
        if r.status_code == 200:
            # Try to get a small sample
            r2 = requests.get(url, timeout=10, stream=True)
            content = next(r2.iter_content(chunk_size=1024)).decode('utf-8', errors='ignore')
            first_line = content.split('\n')[0][:100]
            print(f'  Sample: {first_line}')
        return r.status_code
    except Exception as e:
        print(f'{name}: Error - {e}')
        return None

# Test soil health URL
soil_url = 'https://data.gov.in/sites/default/files/soil_health_card_data.csv'
test_url(soil_url, 'Soil health')

# Test AGMARKNET sample from data.gov.in
agmark_url = 'https://api.data.gov.in/resource/9ef84268-d588-465a-a308-a864a43d0070?api-key=579b464db66ec23bdd000001cdd3946e44ce4aad7209ff7b23ac571b&format=csv&limit=1000'
test_url(agmark_url, 'AGMARKNET API')

# Test crop dataset from UCI (alternative)
uci_url = 'https://archive.ics.uci.edu/ml/machine-learning-databases/00622/CropRecommendation.csv'
test_url(uci_url, 'UCI Crop')

# Test crop dataset from Kaggle via GitHub (another mirror)
kaggle_url = 'https://raw.githubusercontent.com/Shreyas3108/Crop-Recommendation/master/crop_recommendation.csv'
test_url(kaggle_url, 'Kaggle Crop')