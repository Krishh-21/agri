import requests
import json

url = 'https://archive-api.open-meteo.com/v1/archive'
params = {
    'latitude': 19.0760,
    'longitude': 72.8777,
    'start_date': '2023-01-01',
    'end_date': '2023-01-05',
    'daily': 'temperature_2m_max,temperature_2m_min,precipitation_sum',
    'timezone': 'Asia/Kolkata'
}

try:
    r = requests.get(url, params=params, timeout=10)
    print('Status:', r.status_code)
    if r.status_code == 200:
        data = r.json()
        print('First date:', data['daily']['time'][0])
        print('Max temp:', data['daily']['temperature_2m_max'][0])
        print('Min temp:', data['daily']['temperature_2m_min'][0])
        print('Precipitation:', data['daily']['precipitation_sum'][0])
        print('Data looks real (not random)')
    else:
        print('Response:', r.text[:100])
except Exception as e:
    print('Error:', e)