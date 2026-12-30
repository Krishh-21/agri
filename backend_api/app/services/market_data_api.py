"""
Market Data API Service - Fetches real-time agricultural price data
"""
import requests
import json
from typing import Dict, List, Optional
from datetime import datetime, timedelta
import time


class MarketDataAPI:
    """Service to fetch real market data from various APIs"""
    
    def __init__(self):
        self.agmarknet_base_url = "https://agmarknet.gov.in"
        self.cache = {}
        self.cache_duration = 3600  # 1 hour cache
    
    def get_current_price(self, crop_name: str, state: Optional[str] = None) -> Optional[float]:
        """
        Get current market price for a crop
        
        Args:
            crop_name: Name of the crop
            state: Optional state name for regional prices
        
        Returns:
            Current price per kg in INR, or None if unavailable
        """
        # Try AGMARKNET API
        price = self._fetch_agmarknet_price(crop_name, state)
        if price:
            return price
        
        # Fallback to alternative APIs
        price = self._fetch_alternative_price(crop_name)
        return price
    
    def _fetch_agmarknet_price(self, crop_name: str, state: Optional[str] = None) -> Optional[float]:
        """
        Fetch price from AGMARKNET (Agricultural Market Intelligence Network)
        Note: AGMARKNET doesn't have a public REST API, but we can scrape or use their data portal
        """
        try:
            # AGMARKNET data portal URL structure
            # In production, you would need to:
            # 1. Register for AGMARKNET API access
            # 2. Use their official API endpoints
            # 3. Or scrape their data portal (with permission)
            
            # For now, we'll use a proxy approach with public data sources
            # This is a placeholder - replace with actual AGMARKNET API when available
            
            # Alternative: Use commodity price APIs
            return self._fetch_commodity_price(crop_name)
            
        except Exception as e:
            print(f"Error fetching AGMARKNET price: {e}")
            return None
    
    def _fetch_commodity_price(self, crop_name: str) -> Optional[float]:
        """
        Fetch commodity price from alternative sources
        Uses publicly available commodity price APIs
        """
        try:
            # Map crop names to commodity codes
            commodity_map = {
                "rice": "RICE",
                "wheat": "WHEAT",
                "maize": "CORN",
                "cotton": "COTTON",
                "sugarcane": "SUGAR",
                "soybean": "SOYBEANS",
                "groundnut": "PEANUTS",
                "chickpea": "CHICKPEAS"
            }
            
            commodity_code = commodity_map.get(crop_name.lower())
            if not commodity_code:
                return None
            
            # Try Alpha Vantage API (free tier available)
            # Or use other free commodity APIs
            price = self._fetch_alpha_vantage_price(commodity_code)
            if price:
                return price
            
            # Try World Bank Commodity Prices API
            price = self._fetch_world_bank_price(commodity_code, crop_name)
            return price
            
        except Exception as e:
            print(f"Error fetching commodity price: {e}")
            return None
    
    def _fetch_alpha_vantage_price(self, commodity_code: str) -> Optional[float]:
        """
        Fetch from Alpha Vantage Commodity API
        Note: Requires API key (free tier available)
        """
        try:
            # This is a placeholder - you need to:
            # 1. Get API key from https://www.alphavantage.co/support/#api-key
            # 2. Use their commodity endpoint
            
            # Example endpoint (requires API key):
            # url = f"https://www.alphavantage.co/query?function=COMMODITY_PRICES&symbol={commodity_code}&apikey=YOUR_API_KEY"
            
            # For now, return None to use fallback
            return None
            
        except Exception as e:
            print(f"Error fetching Alpha Vantage price: {e}")
            return None
    
    def _fetch_world_bank_price(self, commodity_code: str, crop_name: str) -> Optional[float]:
        """
        Fetch from World Bank Commodity Prices API
        This is a free public API
        """
        try:
            # World Bank Commodity Price Data API
            # Note: Prices are in USD, need conversion to INR
            # And prices are per metric ton, need conversion to per kg
            
            # World Bank API endpoint structure
            # This is a simplified version - actual implementation would use their API
            
            # For production, use:
            # https://api.worldbank.org/v2/country/IND/indicator/...
            
            return None  # Placeholder - implement with actual API call
            
        except Exception as e:
            print(f"Error fetching World Bank price: {e}")
            return None
    
    def _fetch_alternative_price(self, crop_name: str) -> Optional[float]:
        """
        Fetch from alternative free APIs
        """
        try:
            # Try using public commodity price APIs
            # Options:
            # 1. Quandl (requires API key, free tier available)
            # 2. Yahoo Finance (free, but may have rate limits)
            # 3. Investing.com (scraping, requires permission)
            # 4. NCDEX (National Commodity & Derivatives Exchange) - Indian exchange
            
            # For Indian crops, NCDEX would be most relevant
            price = self._fetch_ncdex_price(crop_name)
            return price
            
        except Exception as e:
            print(f"Error fetching alternative price: {e}")
            return None
    
    def _fetch_ncdex_price(self, crop_name: str) -> Optional[float]:
        """
        Fetch from NCDEX (National Commodity & Derivatives Exchange)
        This is the main commodity exchange in India
        """
        try:
            # NCDEX API endpoint
            # Note: May require registration or API access
            # For now, this is a placeholder
            
            # In production:
            # 1. Register for NCDEX API access
            # 2. Use their official endpoints
            # 3. Get real-time or historical prices
            
            return None
            
        except Exception as e:
            print(f"Error fetching NCDEX price: {e}")
            return None
    
    def get_historical_prices(
        self,
        crop_name: str,
        days: int = 30
    ) -> List[Dict]:
        """
        Get historical price data for trend analysis
        
        Args:
            crop_name: Name of the crop
            days: Number of days of historical data
        
        Returns:
            List of price data points
        """
        # In production, fetch from real API
        # For now, return empty list
        return []
    
    def get_price_trend(self, crop_name: str) -> Dict:
        """
        Analyze price trend from historical data
        
        Returns:
            Dictionary with trend information
        """
        historical = self.get_historical_prices(crop_name, days=90)
        
        if not historical:
            return {
                "trend": "unknown",
                "volatility": 0.15,
                "recent_change": 0.0
            }
        
        # Calculate trend from historical data
        prices = [p["price"] for p in historical]
        if len(prices) < 2:
            return {
                "trend": "stable",
                "volatility": 0.15,
                "recent_change": 0.0
            }
        
        recent_change = ((prices[-1] - prices[0]) / prices[0]) * 100 if prices[0] > 0 else 0
        
        if recent_change > 5:
            trend = "increasing"
        elif recent_change < -5:
            trend = "decreasing"
        else:
            trend = "stable"
        
        # Calculate volatility
        if len(prices) > 1:
            price_changes = [(prices[i] - prices[i-1]) / prices[i-1] for i in range(1, len(prices))]
            volatility = abs(sum(price_changes) / len(price_changes)) if price_changes else 0.15
        else:
            volatility = 0.15
        
        return {
            "trend": trend,
            "volatility": min(volatility, 0.5),  # Cap at 50%
            "recent_change": recent_change
        }


# Global instance
market_data_api = MarketDataAPI()



