"""
Indian Crop Database
Common crops grown in India with Hindi names and regional information
"""
INDIAN_CROPS = {
    "rice": {
        "hindi": "चावल",
        "seasons": ["Kharif"],
        "major_states": ["West Bengal", "Punjab", "Uttar Pradesh", "Andhra Pradesh", "Tamil Nadu"],
        "msp_2024": 2200  # Minimum Support Price per quintal in INR
    },
    "wheat": {
        "hindi": "गेहूं",
        "seasons": ["Rabi"],
        "major_states": ["Punjab", "Uttar Pradesh", "Madhya Pradesh", "Haryana"],
        "msp_2024": 2125
    },
    "maize": {
        "hindi": "मक्का",
        "seasons": ["Kharif", "Rabi"],
        "major_states": ["Karnataka", "Madhya Pradesh", "Rajasthan", "Maharashtra"],
        "msp_2024": 2090
    },
    "cotton": {
        "hindi": "कपास",
        "seasons": ["Kharif"],
        "major_states": ["Gujarat", "Maharashtra", "Telangana", "Andhra Pradesh"],
        "msp_2024": 6620
    },
    "sugarcane": {
        "hindi": "गन्ना",
        "seasons": ["Kharif", "Rabi"],
        "major_states": ["Uttar Pradesh", "Maharashtra", "Karnataka", "Tamil Nadu"],
        "msp_2024": 315  # per quintal
    },
    "chickpea": {
        "hindi": "चना",
        "seasons": ["Rabi"],
        "major_states": ["Madhya Pradesh", "Rajasthan", "Maharashtra", "Uttar Pradesh"],
        "msp_2024": 5440
    },
    "potato": {
        "hindi": "आलू",
        "seasons": ["Rabi", "Kharif"],
        "major_states": ["Uttar Pradesh", "West Bengal", "Bihar", "Punjab"],
        "msp_2024": None  # No MSP for vegetables
    },
    "tomato": {
        "hindi": "टमाटर",
        "seasons": ["Kharif", "Rabi"],
        "major_states": ["Andhra Pradesh", "Karnataka", "Madhya Pradesh", "Gujarat"],
        "msp_2024": None
    },
    "banana": {
        "hindi": "केला",
        "seasons": ["Year-round"],
        "major_states": ["Tamil Nadu", "Maharashtra", "Gujarat", "Andhra Pradesh"],
        "msp_2024": None
    },
    "mango": {
        "hindi": "आम",
        "seasons": ["Kharif"],
        "major_states": ["Uttar Pradesh", "Andhra Pradesh", "Karnataka", "Bihar"],
        "msp_2024": None
    }
}

def get_crop_info(crop_name: str) -> dict:
    """Get Indian crop information"""
    crop_lower = crop_name.lower()
    return INDIAN_CROPS.get(crop_lower, {
        "hindi": crop_name,
        "seasons": ["Kharif", "Rabi"],
        "major_states": [],
        "msp_2024": None
    })

def format_currency(amount: float) -> str:
    """Format amount in Indian currency format"""
    return f"₹{amount:,.2f}".replace(',', ',')  # Indian number format



