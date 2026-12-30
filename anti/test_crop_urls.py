import requests

urls = [
    "https://raw.githubusercontent.com/atharvaingle/Crop-Recommendation-Dataset/master/Crop_recommendation.csv",
    "https://raw.githubusercontent.com/Shreyas3108/Crop-Recommendation/master/crop_recommendation.csv",
    "https://archive.ics.uci.edu/ml/machine-learning-databases/00622/Crop%20Recommendation.csv",
    "https://raw.githubusercontent.com/Shreyas3108/Crop-Recommendation/master/data.csv",
]

for url in urls:
    try:
        r = requests.head(url, timeout=5)
        print(f"{url}: {r.status_code}")
        if r.status_code == 200:
            # Try to get first line
            r2 = requests.get(url, timeout=5)
            lines = r2.text.split('\n')
            print(f"  First line: {lines[0][:100]}")
    except Exception as e:
        print(f"{url}: Error - {e}")