"""
Populate Knowledge Base with comprehensive crop information in multiple languages
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.db.database import SessionLocal
from app.models.extended import KnowledgeArticle
from datetime import datetime

# Comprehensive crop information in English and Hindi
CROP_KNOWLEDGE = {
    "rice": {
        "en": {
            "title": "Rice (Oryza sativa) - Complete Growing Guide",
            "content": """
# Rice Cultivation Guide

## Overview
Rice (Oryza sativa) is the staple food for more than half of the world's population, especially in Asia. In India, it's primarily grown in the Kharif season.

## Climate Requirements
- **Temperature**: 20-37°C (optimum 25-30°C)
- **Rainfall**: 100-200 cm annually
- **Humidity**: 80-90% during growing season
- **Sunlight**: Full sun required

## Soil Requirements
- **pH**: 5.5-7.0 (slightly acidic to neutral)
- **Soil Type**: Clay loam, alluvial soil
- **Drainage**: Requires good water retention
- **Organic Matter**: 1-2% organic carbon

## Planting
- **Season**: Kharif (June-September)
- **Seed Rate**: 20-30 kg/acre for direct seeding
- **Spacing**: 20x15 cm
- **Depth**: 2-3 cm

## Water Management
- **Transplanting**: 5-7 cm standing water
- **Vegetative**: 5-10 cm standing water
- **Reproductive**: 10-15 cm standing water
- **Maturity**: Gradual drainage 2 weeks before harvest

## Fertilizer Requirements (per acre)
- **Nitrogen**: 80-120 kg (split into 3-4 applications)
- **Phosphorus**: 40-60 kg (basal application)
- **Potassium**: 40-60 kg (basal application)
- **Zinc**: 5-10 kg (if deficient)

## Common Diseases
1. **Blast (Pyricularia oryzae)**: Use resistant varieties, fungicides
2. **Bacterial Leaf Blight**: Use certified seeds, avoid water stress
3. **Sheath Blight**: Proper spacing, fungicide application
4. **Brown Spot**: Balanced fertilization, crop rotation

## Common Pests
1. **Stem Borer**: Use pheromone traps, biological control
2. **Leaf Folder**: Natural predators, neem-based pesticides
3. **Brown Planthopper**: Resistant varieties, proper water management
4. **Gall Midge**: Early planting, resistant varieties

## Harvesting
- **Maturity**: 120-150 days after sowing
- **Moisture**: 20-22% at harvest
- **Yield**: 2,500-4,000 kg/acre (varies by variety)

## Post-Harvest
- **Drying**: Reduce moisture to 14% for storage
- **Storage**: Cool, dry place with proper ventilation
- **MSP 2024**: ₹2,200 per quintal

## Major Growing States
West Bengal, Punjab, Uttar Pradesh, Andhra Pradesh, Tamil Nadu
""",
            "category": "crop",
            "tags": "rice, cereal, kharif, staple food, paddy"
        },
        "hi": {
            "title": "चावल (Oryza sativa) - पूर्ण उत्पादन गाइड",
            "content": """
# चावल की खेती गाइड

## अवलोकन
चावल (Oryza sativa) दुनिया की आधी से अधिक आबादी, विशेष रूप से एशिया में, का मुख्य भोजन है। भारत में, यह मुख्य रूप से खरीफ मौसम में उगाया जाता है।

## जलवायु आवश्यकताएं
- **तापमान**: 20-37°C (इष्टतम 25-30°C)
- **वर्षा**: वार्षिक 100-200 सेमी
- **आर्द्रता**: बढ़ते मौसम के दौरान 80-90%
- **सूर्य का प्रकाश**: पूर्ण सूर्य आवश्यक

## मिट्टी की आवश्यकताएं
- **pH**: 5.5-7.0 (थोड़ा अम्लीय से तटस्थ)
- **मिट्टी का प्रकार**: चिकनी दोमट, जलोढ़ मिट्टी
- **जल निकासी**: अच्छे जल प्रतिधारण की आवश्यकता
- **कार्बनिक पदार्थ**: 1-2% कार्बनिक कार्बन

## रोपण
- **मौसम**: खरीफ (जून-सितंबर)
- **बीज दर**: प्रत्यक्ष बुवाई के लिए 20-30 किग्रा/एकड़
- **अंतराल**: 20x15 सेमी
- **गहराई**: 2-3 सेमी

## जल प्रबंधन
- **रोपाई**: 5-7 सेमी खड़ा पानी
- **वानस्पतिक**: 5-10 सेमी खड़ा पानी
- **प्रजनन**: 10-15 सेमी खड़ा पानी
- **परिपक्वता**: कटाई से 2 सप्ताह पहले धीरे-धीरे जल निकासी

## उर्वरक आवश्यकताएं (प्रति एकड़)
- **नाइट्रोजन**: 80-120 किग्रा (3-4 अनुप्रयोगों में विभाजित)
- **फॉस्फोरस**: 40-60 किग्रा (आधार अनुप्रयोग)
- **पोटेशियम**: 40-60 किग्रा (आधार अनुप्रयोग)
- **जिंक**: 5-10 किग्रा (यदि कमी हो)

## सामान्य रोग
1. **ब्लास्ट**: प्रतिरोधी किस्में, कवकनाशी का उपयोग
2. **जीवाणु पत्ती ब्लाइट**: प्रमाणित बीज, जल तनाव से बचें
3. **शीथ ब्लाइट**: उचित अंतराल, कवकनाशी अनुप्रयोग
4. **ब्राउन स्पॉट**: संतुलित उर्वरक, फसल चक्र

## सामान्य कीट
1. **तना छेदक**: फेरोमोन जाल, जैविक नियंत्रण
2. **पत्ती मोड़क**: प्राकृतिक शिकारी, नीम-आधारित कीटनाशक
3. **ब्राउन प्लांटहॉपर**: प्रतिरोधी किस्में, उचित जल प्रबंधन
4. **गॉल मिज**: जल्दी रोपण, प्रतिरोधी किस्में

## कटाई
- **परिपक्वता**: बुवाई के 120-150 दिन बाद
- **नमी**: कटाई पर 20-22%
- **उपज**: 2,500-4,000 किग्रा/एकड़ (किस्म के अनुसार भिन्न)

## कटाई के बाद
- **सुखाना**: भंडारण के लिए नमी को 14% तक कम करें
- **भंडारण**: उचित वेंटिलेशन के साथ ठंडी, सूखी जगह
- **MSP 2024**: ₹2,200 प्रति क्विंटल

## प्रमुख उत्पादक राज्य
पश्चिम बंगाल, पंजाब, उत्तर प्रदेश, आंध्र प्रदेश, तमिलनाडु
""",
            "category": "crop",
            "tags": "चावल, अनाज, खरीफ, मुख्य भोजन, धान"
        }
    },
    "wheat": {
        "en": {
            "title": "Wheat (Triticum aestivum) - Complete Growing Guide",
            "content": """
# Wheat Cultivation Guide

## Overview
Wheat is the second most important cereal crop in India after rice. It's primarily grown in the Rabi season (winter).

## Climate Requirements
- **Temperature**: 10-25°C (optimum 15-20°C during growing)
- **Rainfall**: 30-100 cm (supplemental irrigation often needed)
- **Humidity**: 50-60% during grain filling
- **Sunlight**: Full sun, 6-8 hours daily

## Soil Requirements
- **pH**: 6.0-7.5 (neutral to slightly alkaline)
- **Soil Type**: Well-drained loam, clay loam
- **Drainage**: Good drainage essential
- **Organic Matter**: 0.8-1.2% organic carbon

## Planting
- **Season**: Rabi (October-November)
- **Seed Rate**: 40-50 kg/acre
- **Spacing**: 20-23 cm between rows
- **Depth**: 5-6 cm

## Water Management
- **Critical Stages**: Crown root initiation, tillering, jointing, booting, heading, milking, dough
- **Irrigation**: 4-6 irrigations (25-30 cm each)
- **Total Water**: 400-500 mm

## Fertilizer Requirements (per acre)
- **Nitrogen**: 100-120 kg (split: 1/3 basal, 1/3 at tillering, 1/3 at booting)
- **Phosphorus**: 50-60 kg (basal application)
- **Potassium**: 40-50 kg (basal application)
- **Zinc**: 5 kg (if deficient)

## Common Diseases
1. **Rust (Leaf, Stem, Stripe)**: Resistant varieties, fungicides
2. **Karnal Bunt**: Seed treatment, crop rotation
3. **Loose Smut**: Seed treatment with fungicides
4. **Powdery Mildew**: Proper spacing, fungicide application

## Common Pests
1. **Aphids**: Natural predators, insecticides
2. **Termites**: Deep plowing, seed treatment
3. **Army Worm**: Early detection, biological control
4. **Cutworms**: Crop rotation, clean cultivation

## Harvesting
- **Maturity**: 120-150 days after sowing
- **Moisture**: 20-25% at harvest
- **Yield**: 2,000-3,500 kg/acre (varies by variety and management)

## Post-Harvest
- **Drying**: Reduce moisture to 12% for storage
- **Storage**: Cool, dry, well-ventilated storage
- **MSP 2024**: ₹2,125 per quintal

## Major Growing States
Punjab, Uttar Pradesh, Madhya Pradesh, Haryana, Rajasthan
""",
            "category": "crop",
            "tags": "wheat, cereal, rabi, winter crop, bread"
        },
        "hi": {
            "title": "गेहूं (Triticum aestivum) - पूर्ण उत्पादन गाइड",
            "content": """
# गेहूं की खेती गाइड

## अवलोकन
गेहूं चावल के बाद भारत में दूसरी सबसे महत्वपूर्ण अनाज की फसल है। यह मुख्य रूप से रबी मौसम (सर्दी) में उगाया जाता है।

## जलवायु आवश्यकताएं
- **तापमान**: 10-25°C (बढ़ते समय इष्टतम 15-20°C)
- **वर्षा**: 30-100 सेमी (अक्सर पूरक सिंचाई की आवश्यकता)
- **आर्द्रता**: दाना भरने के दौरान 50-60%
- **सूर्य का प्रकाश**: पूर्ण सूर्य, दैनिक 6-8 घंटे

## मिट्टी की आवश्यकताएं
- **pH**: 6.0-7.5 (तटस्थ से थोड़ा क्षारीय)
- **मिट्टी का प्रकार**: अच्छी जल निकासी वाली दोमट, चिकनी दोमट
- **जल निकासी**: अच्छी जल निकासी आवश्यक
- **कार्बनिक पदार्थ**: 0.8-1.2% कार्बनिक कार्बन

## रोपण
- **मौसम**: रबी (अक्टूबर-नवंबर)
- **बीज दर**: 40-50 किग्रा/एकड़
- **अंतराल**: पंक्तियों के बीच 20-23 सेमी
- **गहराई**: 5-6 सेमी

## जल प्रबंधन
- **महत्वपूर्ण चरण**: क्राउन रूट प्रारंभ, कल्ले निकलना, जोड़ना, बूटिंग, हेडिंग, दूधिया, आटा
- **सिंचाई**: 4-6 सिंचाई (प्रत्येक 25-30 सेमी)
- **कुल पानी**: 400-500 मिमी

## उर्वरक आवश्यकताएं (प्रति एकड़)
- **नाइट्रोजन**: 100-120 किग्रा (विभाजित: 1/3 आधार, 1/3 कल्ले निकलने पर, 1/3 बूटिंग पर)
- **फॉस्फोरस**: 50-60 किग्रा (आधार अनुप्रयोग)
- **पोटेशियम**: 40-50 किग्रा (आधार अनुप्रयोग)
- **जिंक**: 5 किग्रा (यदि कमी हो)

## सामान्य रोग
1. **रस्ट (पत्ती, तना, धारी)**: प्रतिरोधी किस्में, कवकनाशी
2. **कर्णल बंट**: बीज उपचार, फसल चक्र
3. **ढीला स्मट**: कवकनाशी के साथ बीज उपचार
4. **पाउडरी मिल्ड्यू**: उचित अंतराल, कवकनाशी अनुप्रयोग

## सामान्य कीट
1. **एफिड्स**: प्राकृतिक शिकारी, कीटनाशक
2. **दीमक**: गहरी जुताई, बीज उपचार
3. **आर्मी वर्म**: जल्दी पहचान, जैविक नियंत्रण
4. **कटवर्म**: फसल चक्र, साफ खेती

## कटाई
- **परिपक्वता**: बुवाई के 120-150 दिन बाद
- **नमी**: कटाई पर 20-25%
- **उपज**: 2,000-3,500 किग्रा/एकड़ (किस्म और प्रबंधन के अनुसार भिन्न)

## कटाई के बाद
- **सुखाना**: भंडारण के लिए नमी को 12% तक कम करें
- **भंडारण**: ठंडा, सूखा, अच्छी तरह हवादार भंडारण
- **MSP 2024**: ₹2,125 प्रति क्विंटल

## प्रमुख उत्पादक राज्य
पंजाब, उत्तर प्रदेश, मध्य प्रदेश, हरियाणा, राजस्थान
""",
            "category": "crop",
            "tags": "गेहूं, अनाज, रबी, सर्दी की फसल, रोटी"
        }
    }
}

# Extended crop list with basic info (will add full details)
ALL_CROPS = [
    "rice", "wheat", "maize", "cotton", "chickpea", "sugarcane",
    "potato", "tomato", "groundnut", "soybean", "mustard", "barley",
    "kidneybeans", "pigeonpeas", "mothbeans", "mungbean", "blackgram",
    "lentil", "pomegranate", "banana", "mango", "grapes", "watermelon",
    "muskmelon", "apple", "orange", "papaya", "coconut", "jute", "coffee"
]

def create_crop_article(crop_name, lang, title, content, category, tags):
    """Create a knowledge article for a crop"""
    return KnowledgeArticle(
        title=title,
        content=content,
        category=category,
        tags=tags,
        author="AgriOptimize System",
        views=0,
        is_featured=True,
        created_at=datetime.utcnow()
    )

def populate_knowledge_base():
    """Populate knowledge base with crop information"""
    db = SessionLocal()
    
    try:
        # Add detailed crop articles (rice and wheat have full details)
        for crop_name, crop_data in CROP_KNOWLEDGE.items():
            # English version
            en_article = create_crop_article(
                crop_name,
                "en",
                crop_data["en"]["title"],
                crop_data["en"]["content"],
                crop_data["en"]["category"],
                crop_data["en"]["tags"]
            )
            db.add(en_article)
            
            # Hindi version
            hi_article = create_crop_article(
                crop_name,
                "hi",
                crop_data["hi"]["title"],
                crop_data["hi"]["content"],
                crop_data["hi"]["category"],
                crop_data["hi"]["tags"]
            )
            db.add(hi_article)
        
        # Add basic articles for other crops (can be expanded later)
        basic_crops = {
            "maize": {"en": "Maize", "hi": "मक्का"},
            "cotton": {"en": "Cotton", "hi": "कपास"},
            "chickpea": {"en": "Chickpea", "hi": "चना"},
            "sugarcane": {"en": "Sugarcane", "hi": "गन्ना"},
            "potato": {"en": "Potato", "hi": "आलू"},
            "tomato": {"en": "Tomato", "hi": "टमाटर"},
            "banana": {"en": "Banana", "hi": "केला"},
            "mango": {"en": "Mango", "hi": "आम"}
        }
        
        for crop_name, names in basic_crops.items():
            if crop_name not in CROP_KNOWLEDGE:
                # English basic article
                en_content = f"# {names['en']} Cultivation\n\nComprehensive information about {names['en'].lower()} cultivation, including soil requirements, planting methods, water management, fertilizer needs, common diseases and pests, harvesting techniques, and post-harvest management."
                en_article = create_crop_article(
                    crop_name, "en",
                    f"{names['en']} - Growing Guide",
                    en_content,
                    "crop",
                    f"{crop_name}, cultivation, farming"
                )
                db.add(en_article)
                
                # Hindi basic article
                hi_content = f"# {names['hi']} की खेती\n\n{names['hi']} की खेती के बारे में व्यापक जानकारी, जिसमें मिट्टी की आवश्यकताएं, रोपण विधियां, जल प्रबंधन, उर्वरक आवश्यकताएं, सामान्य रोग और कीट, कटाई तकनीक, और कटाई के बाद प्रबंधन शामिल है।"
                hi_article = create_crop_article(
                    crop_name, "hi",
                    f"{names['hi']} - उत्पादन गाइड",
                    hi_content,
                    "crop",
                    f"{crop_name}, खेती, कृषि"
                )
                db.add(hi_article)
        
        db.commit()
        print(f"✓ Successfully populated knowledge base with crop information")
        print(f"  - Added detailed articles for: {', '.join(CROP_KNOWLEDGE.keys())}")
        print(f"  - Added basic articles for additional crops")
        
    except Exception as e:
        db.rollback()
        print(f"✗ Error populating knowledge base: {e}")
        raise
    finally:
        db.close()

if __name__ == "__main__":
    populate_knowledge_base()


