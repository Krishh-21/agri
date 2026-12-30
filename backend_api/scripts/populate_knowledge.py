"""
Populate Knowledge Base with sample articles
"""
from app.db.database import SessionLocal
from app.models.extended import KnowledgeArticle

def populate_knowledge():
    """Add sample knowledge base articles"""
    db = SessionLocal()
    
    articles = [
        {
            "title": "Best Practices for Rice Cultivation in India",
            "content": """Rice is one of the most important crops in India. Here are some best practices:

1. **Land Preparation**: Prepare the field with proper leveling and puddling
2. **Seed Selection**: Use certified seeds with high germination rate
3. **Sowing**: Optimal time is June-July for Kharif season
4. **Water Management**: Maintain 5-7 cm water level during growth
5. **Fertilizer**: Apply NPK in ratio 120:60:60 kg per hectare
6. **Pest Control**: Monitor for stem borer and leaf folder
7. **Harvesting**: Harvest when 80% grains turn golden yellow

Proper management can yield 4-5 tons per hectare.""",
            "category": "crop",
            "tags": "rice, cultivation, kharif",
            "author": "AgriOptimize Team",
            "is_featured": True
        },
        {
            "title": "Managing Common Pests in Cotton Fields",
            "content": """Cotton is susceptible to various pests. Here's how to manage them:

**Common Pests:**
1. **Bollworm**: Use Bt cotton varieties or apply appropriate insecticides
2. **Aphids**: Apply neem oil or systemic insecticides
3. **Whitefly**: Use yellow sticky traps and insecticides
4. **Thrips**: Apply dimethoate or imidacloprid

**Prevention:**
- Crop rotation
- Use resistant varieties
- Maintain field hygiene
- Regular monitoring

**Treatment:**
- Apply pesticides at recommended doses
- Follow integrated pest management (IPM)
- Avoid excessive use of chemicals""",
            "category": "pest",
            "tags": "cotton, pest, management",
            "author": "AgriOptimize Team",
            "is_featured": True
        },
        {
            "title": "Organic Fertilizer Alternatives",
            "content": """Organic fertilizers are essential for sustainable farming:

**Types of Organic Fertilizers:**
1. **Compost**: Rich in nutrients, improves soil structure
2. **Vermicompost**: High-quality organic matter from earthworms
3. **Farmyard Manure**: Traditional and effective
4. **Green Manure**: Leguminous crops plowed into soil
5. **Biofertilizers**: Microorganisms that enhance nutrient availability

**Benefits:**
- Improves soil health
- Reduces chemical dependency
- Environmentally friendly
- Cost-effective in long run

**Application:**
- Apply 5-10 tons per hectare
- Mix well with soil before planting
- Can be combined with chemical fertilizers""",
            "category": "fertilizer",
            "tags": "organic, fertilizer, sustainable",
            "author": "AgriOptimize Team",
            "is_featured": False
        },
        {
            "title": "Drip Irrigation System Setup Guide",
            "content": """Drip irrigation is efficient and water-saving:

**Components:**
1. Water source (well, tank)
2. Pump and filters
3. Main and sub-main pipes
4. Drip lines with emitters
5. Valves and controllers

**Installation Steps:**
1. Plan the layout based on field size
2. Install main pipeline
3. Lay drip lines with proper spacing (30-60 cm)
4. Install filters and pressure regulators
5. Test the system

**Benefits:**
- 30-50% water saving
- Reduced weed growth
- Better nutrient application
- Higher yields

**Maintenance:**
- Clean filters regularly
- Check for leaks
- Flush lines periodically""",
            "category": "irrigation",
            "tags": "drip, irrigation, water-saving",
            "author": "AgriOptimize Team",
            "is_featured": False
        },
        {
            "title": "Understanding Soil pH and Its Impact",
            "content": """Soil pH affects nutrient availability:

**pH Scale:**
- 0-6.5: Acidic
- 6.5-7.5: Neutral (optimal)
- 7.5-14: Alkaline

**Impact on Crops:**
- Most crops prefer pH 6.0-7.5
- Acidic soil: Add lime
- Alkaline soil: Add sulfur or organic matter

**Testing:**
- Use pH meter or test kit
- Test multiple locations
- Test before each season

**Adjustment:**
- Lime for acidic: 1-2 tons per hectare
- Sulfur for alkaline: 500-1000 kg per hectare
- Organic matter helps buffer pH""",
            "category": "soil",
            "tags": "soil, pH, nutrients",
            "author": "AgriOptimize Team",
            "is_featured": False
        }
    ]
    
    try:
        for article_data in articles:
            # Check if article already exists
            existing = db.query(KnowledgeArticle).filter(
                KnowledgeArticle.title == article_data["title"]
            ).first()
            
            if not existing:
                article = KnowledgeArticle(**article_data)
                db.add(article)
        
        db.commit()
        print(f"✅ Added {len(articles)} knowledge base articles!")
    except Exception as e:
        print(f"❌ Error: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    populate_knowledge()

