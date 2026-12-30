"""
Wikipedia API Service for fetching crop information
"""
import requests
import re
from typing import Optional, Dict, List
from datetime import datetime

# Wikipedia API base URL
WIKIPEDIA_API_URL = "https://en.wikipedia.org/api/rest_v1"
WIKIPEDIA_HINDI_API_URL = "https://hi.wikipedia.org/api/rest_v1"

# Crop name mapping to Wikipedia article titles
CROP_WIKIPEDIA_MAP = {
    "rice": "Rice",
    "wheat": "Wheat",
    "maize": "Maize",
    "corn": "Maize",
    "cotton": "Cotton",
    "chickpea": "Chickpea",
    "sugarcane": "Sugarcane",
    "potato": "Potato",
    "tomato": "Tomato",
    "banana": "Banana",
    "mango": "Mango",
    "groundnut": "Peanut",
    "peanut": "Peanut",
    "soybean": "Soybean",
    "mustard": "Mustard plant",
    "barley": "Barley",
    "kidneybeans": "Kidney bean",
    "pigeonpeas": "Pigeon pea",
    "mothbeans": "Vigna aconitifolia",
    "mungbean": "Mung bean",
    "blackgram": "Black gram",
    "lentil": "Lentil",
    "pomegranate": "Pomegranate",
    "grapes": "Grape",
    "watermelon": "Watermelon",
    "muskmelon": "Muskmelon",
    "apple": "Apple",
    "orange": "Orange (fruit)",
    "papaya": "Papaya",
    "coconut": "Coconut",
    "jute": "Jute",
    "coffee": "Coffee"
}

# Hindi crop name mapping
CROP_WIKIPEDIA_HINDI_MAP = {
    "rice": "चावल",
    "wheat": "गेहूँ",
    "maize": "मक्का",
    "cotton": "कपास",
    "chickpea": "चना",
    "sugarcane": "गन्ना",
    "potato": "आलू",
    "tomato": "टमाटर",
    "banana": "केला",
    "mango": "आम"
}


def clean_wikipedia_text(text: str) -> str:
    """Clean Wikipedia text by removing references and formatting"""
    # Remove reference tags [1], [2], etc.
    text = re.sub(r'\[\d+\]', '', text)
    # Remove multiple spaces
    text = re.sub(r'\s+', ' ', text)
    # Remove citation templates
    text = re.sub(r'\{\{cite.*?\}\}', '', text)
    return text.strip()


def get_wikipedia_article_title(crop_name: str, lang: str = "en") -> Optional[str]:
    """Get Wikipedia article title for a crop"""
    crop_lower = crop_name.lower()
    
    if lang == "hi":
        return CROP_WIKIPEDIA_HINDI_MAP.get(crop_lower)
    
    return CROP_WIKIPEDIA_MAP.get(crop_lower, crop_name.title())


def fetch_wikipedia_summary(title: str, lang: str = "en") -> Optional[Dict]:
    """
    Fetch Wikipedia article summary
    Returns: dict with title, extract, and url
    """
    base_url = WIKIPEDIA_HINDI_API_URL if lang == "hi" else WIKIPEDIA_API_URL
    url = f"{base_url}/page/summary/{title}"
    
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            data = response.json()
            return {
                "title": data.get("title", title),
                "extract": clean_wikipedia_text(data.get("extract", "")),
                "url": data.get("content_urls", {}).get("desktop", {}).get("page", ""),
                "thumbnail": data.get("thumbnail", {}).get("source", "") if data.get("thumbnail") else None
            }
        return None
    except Exception as e:
        print(f"Error fetching Wikipedia summary: {e}")
        return None


def fetch_wikipedia_full_article(title: str, lang: str = "en") -> Optional[Dict]:
    """
    Fetch full Wikipedia article content with all sections
    Returns: dict with title, full content, and url
    """
    from urllib.parse import quote
    base_url = WIKIPEDIA_HINDI_API_URL if lang == "hi" else WIKIPEDIA_API_URL
    encoded_title = quote(title.replace(" ", "_"))
    
    try:
        # Get full article content (not just summary)
        # Use the mobile HTML endpoint which has cleaner structure
        url = f"{base_url}/page/mobile-sections/{encoded_title}"
        response = requests.get(url, timeout=20, headers={"User-Agent": "AgriOptimize/1.0"})
        
        if response.status_code == 200:
            data = response.json()
            
            # Extract all sections
            sections = []
            for section in data.get("sections", []):
                section_text = section.get("text", "")
                if section_text:
                    # Clean HTML tags and extract text
                    import re
                    from html import unescape
                    # Remove HTML tags
                    text = re.sub(r'<[^>]+>', '', section_text)
                    text = unescape(text)
                    text = clean_wikipedia_text(text)
                    
                    if text and len(text) > 50:  # Only include substantial sections
                        sections.append({
                            "heading": section.get("line", ""),
                            "content": text
                        })
            
            # Get summary for introduction
            summary_data = fetch_wikipedia_summary(title, lang)
            
            # Combine all content
            full_content = ""
            if summary_data and summary_data.get("extract"):
                full_content += f"# {summary_data.get('title', title)}\n\n"
                full_content += f"{summary_data.get('extract', '')}\n\n"
            
            # Add all sections
            for section in sections:
                if section["heading"]:
                    full_content += f"## {section['heading']}\n\n"
                full_content += f"{section['content']}\n\n"
            
            return {
                "title": summary_data.get("title", title) if summary_data else title,
                "content": full_content.strip(),
                "extract": summary_data.get("extract", "") if summary_data else "",
                "url": summary_data.get("url", "") if summary_data else f"https://{'hi' if lang == 'hi' else 'en'}.wikipedia.org/wiki/{encoded_title}",
                "thumbnail": summary_data.get("thumbnail", "") if summary_data else None,
                "sections": sections
            }
        
        # Fallback to summary if full article fails
        summary_data = fetch_wikipedia_summary(title, lang)
        if summary_data:
            return {
                "title": summary_data.get("title", title),
                "content": f"# {summary_data.get('title', title)}\n\n{summary_data.get('extract', '')}",
                "extract": summary_data.get("extract", ""),
                "url": summary_data.get("url", ""),
                "thumbnail": summary_data.get("thumbnail", "")
            }
        
        return None
    except Exception as e:
        print(f"Error fetching Wikipedia full article for {title}: {e}")
        # Fallback to summary
        return fetch_wikipedia_summary(title, lang)


def search_wikipedia(query: str, lang: str = "en", limit: int = 5) -> List[Dict]:
    """
    Search Wikipedia for articles
    Returns: list of article titles and snippets
    """
    base_url = WIKIPEDIA_HINDI_API_URL if lang == "hi" else WIKIPEDIA_API_URL
    url = f"{base_url}/page/search/{query}"
    
    try:
        response = requests.get(url, params={"limit": limit}, timeout=10)
        if response.status_code == 200:
            data = response.json()
            results = []
            for page in data.get("pages", [])[:limit]:
                results.append({
                    "title": page.get("title", ""),
                    "key": page.get("key", ""),
                    "excerpt": clean_wikipedia_text(page.get("excerpt", ""))
                })
            return results
        return []
    except Exception as e:
        print(f"Error searching Wikipedia: {e}")
        return []


def get_crop_wikipedia_info(crop_name: str, lang: str = "en", full_content: bool = True) -> Optional[Dict]:
    """
    Get Wikipedia information for a crop
    Args:
        crop_name: Name of the crop
        lang: Language code (en, hi)
        full_content: Whether to fetch full article or just summary (default: True for full content)
    Returns:
        Dictionary with crop information from Wikipedia
    """
    title = get_wikipedia_article_title(crop_name, lang)
    if not title:
        # Try searching if direct mapping fails
        search_results = search_wikipedia(crop_name, lang, limit=1)
        if search_results:
            title = search_results[0]["title"]
        else:
            title = crop_name.title() if lang == "en" else crop_name
    
    # Always fetch full content for detailed information
    if full_content:
        return fetch_wikipedia_full_article(title, lang)
    else:
        return fetch_wikipedia_summary(title, lang)


def format_wikipedia_content_for_kb(wikipedia_data: Dict, crop_name: str) -> str:
    """
    Format Wikipedia content for knowledge base article
    """
    if not wikipedia_data:
        return f"# {crop_name.title()}\n\nInformation about {crop_name}."
    
    title = wikipedia_data.get("title", crop_name.title())
    extract = wikipedia_data.get("extract", "")
    url = wikipedia_data.get("url", "")
    
    content = f"# {title}\n\n"
    content += f"{extract}\n\n"
    
    if url:
        content += f"---\n\n*Source: [Wikipedia]({url})*\n"
    
    return content

