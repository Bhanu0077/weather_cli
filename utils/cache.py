"""
Caching utilities for weather data
"""

import time
from typing import Optional, Dict
from . import storage


class WeatherCache:
    """Manages weather data caching"""
    
    def __init__(self, cache_duration: int = 3600):
        """
        Initialize cache
        
        Args:
            cache_duration: Cache validity in seconds (default 1 hour)
        """
        self.cache_duration = cache_duration
    
    def is_valid(self, location: str, timestamp: Optional[float] = None) -> bool:
        """Check if cached data is still valid"""
        if timestamp is None:
            cached = storage.get_cached_weather(location)
            if not cached or 'timestamp' not in cached:
                return False
            timestamp = cached['timestamp']
        
        return (time.time() - timestamp) < self.cache_duration
    
    def get(self, location: str) -> Optional[Dict]:
        """Get cached weather data if valid"""
        cached = storage.get_cached_weather(location)
        if cached and self.is_valid(location, cached.get('timestamp')):
            return cached
        return None
    
    def set(self, location: str, data: Dict):
        """Cache weather data"""
        data['timestamp'] = time.time()
        storage.cache_weather(location, data)
    
    def clear(self, location: Optional[str] = None):
        """Clear cache for a location or all locations"""
        data = storage.load_data()
        if not data.get('cache'):
            return
        
        if location:
            if location in data['cache']:
                del data['cache'][location]
        else:
            data['cache'] = {}
        
        storage.save_data(data)
