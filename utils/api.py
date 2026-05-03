"""
API utilities for fetching weather data
"""

import json
from typing import Dict, Optional, Tuple
from urllib import request, parse
from .cache import WeatherCache
from . import storage


class WeatherAPI:
    """Interface for weather data fetching"""
    
    # Using Open-Meteo API (free, no key required)
    BASE_URL = "https://api.open-meteo.com/v1"
    GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1"
    
    def __init__(self):
        self.cache = WeatherCache()
    
    def get_coordinates(self, location: str) -> Optional[Tuple[float, float]]:
        """
        Get coordinates for a location
        Supports: city name, "lat,lng", or ZIP code
        """
        # Check if it's already coordinates
        if ',' in location:
            try:
                lat, lng = map(float, location.split(','))
                return (lat, lng)
            except ValueError:
                pass
        
        try:
            # Try geocoding API with proper URL encoding
            encoded_location = parse.quote(location)
            url = f"{self.GEOCODING_URL}/search?name={encoded_location}&count=1&language=en&format=json"
            response = request.urlopen(url, timeout=5)
            data = json.loads(response.read().decode())
            
            if data.get('results'):
                result = data['results'][0]
                return (result['latitude'], result['longitude'])
        except Exception as e:
            print(f"Geocoding error: {e}")
        
        return None
    
    def get_current_weather(self, location: str, unit: str = 'C') -> Optional[Dict]:
        """
        Fetch current weather for a location
        
        Args:
            location: City name, coordinates, or ZIP code
            unit: Temperature unit (C/F/K)
        
        Returns:
            Weather data dictionary or None
        """
        # Check cache first
        cached = self.cache.get(location)
        if cached:
            return cached
        
        coords = self.get_coordinates(location)
        if not coords:
            return None
        
        lat, lng = coords
        
        try:
            params = {
                'latitude': lat,
                'longitude': lng,
                'current': 'temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m,is_day',
                'temperature_unit': 'celsius'
            }
            
            query = '&'.join(f"{k}={v}" for k, v in params.items())
            url = f"{self.BASE_URL}/forecast?{query}"
            
            response = request.urlopen(url, timeout=5)
            data = json.loads(response.read().decode())
            
            current = data.get('current', {})
            weather_data = {
                'location': location,
                'coordinates': {'lat': lat, 'lng': lng},
                'current': {
                    'temperature': self._convert_temperature(current.get('temperature_2m', 0), unit),
                    'temperature_unit': unit,
                    'humidity': current.get('relative_humidity_2m', 0),
                    'wind_speed': current.get('wind_speed_10m', 0),
                    'description': self._get_weather_description(current.get('weather_code', 0)),
                    'is_day': current.get('is_day', True)
                }
            }
            
            # Cache the result
            self.cache.set(location, weather_data)
            return weather_data
        
        except Exception as e:
            print(f"API error: {e}")
            return None
    
    def get_forecast(self, location: str, days: int = 5, unit: str = 'C', 
                    hourly: bool = False) -> Optional[Dict]:
        """
        Fetch weather forecast
        
        Args:
            location: City name, coordinates, or ZIP code
            days: Number of forecast days (1-14)
            unit: Temperature unit (C/F/K)
            hourly: Include hourly data
        
        Returns:
            Forecast data dictionary or None
        """
        days = max(1, min(14, days))
        
        coords = self.get_coordinates(location)
        if not coords:
            return None
        
        lat, lng = coords
        
        try:
            params = {
                'latitude': lat,
                'longitude': lng,
                'daily': 'temperature_2m_max,temperature_2m_min,weather_code,precipitation_sum',
                'temperature_unit': 'celsius',
                'forecast_days': days
            }
            
            if hourly:
                params['hourly'] = 'temperature_2m,weather_code,precipitation'
            
            query = '&'.join(f"{k}={v}" for k, v in params.items())
            url = f"{self.BASE_URL}/forecast?{query}"
            
            response = request.urlopen(url, timeout=5)
            data = json.loads(response.read().decode())
            
            forecast_data = {
                'location': location,
                'coordinates': {'lat': lat, 'lng': lng},
                'daily': []
            }
            
            daily = data.get('daily', {})
            for i in range(len(daily.get('time', []))):
                day = {
                    'date': daily['time'][i],
                    'temp_max': self._convert_temperature(daily['temperature_2m_max'][i], unit),
                    'temp_min': self._convert_temperature(daily['temperature_2m_min'][i], unit),
                    'description': self._get_weather_description(daily['weather_code'][i]),
                    'precipitation': daily['precipitation_sum'][i]
                }
                forecast_data['daily'].append(day)
            
            if hourly and 'hourly' in data:
                forecast_data['hourly'] = data['hourly']
            
            return forecast_data
        
        except Exception as e:
            print(f"API error: {e}")
            return None
    
    @staticmethod
    def _convert_temperature(temp_c: float, unit: str) -> float:
        """Convert temperature between units"""
        if unit == 'F':
            return round((temp_c * 9/5) + 32, 1)
        elif unit == 'K':
            return round(temp_c + 273.15, 1)
        return round(temp_c, 1)
    
    @staticmethod
    def _get_weather_description(code: int) -> str:
        """Get weather description from WMO code"""
        weather_codes = {
            0: 'Clear',
            1: 'Mainly Clear',
            2: 'Partly Cloudy',
            3: 'Overcast',
            45: 'Foggy',
            48: 'Freezing Fog',
            51: 'Light Drizzle',
            53: 'Moderate Drizzle',
            55: 'Dense Drizzle',
            61: 'Slight Rain',
            63: 'Moderate Rain',
            65: 'Heavy Rain',
            71: 'Slight Snow',
            73: 'Moderate Snow',
            75: 'Heavy Snow',
            77: 'Snow Grains',
            80: 'Slight Rain Showers',
            81: 'Moderate Rain Showers',
            82: 'Violent Rain Showers',
            85: 'Slight Snow Showers',
            86: 'Heavy Snow Showers',
            95: 'Thunderstorm',
            96: 'Thunderstorm with Slight Hail',
            99: 'Thunderstorm with Heavy Hail'
        }
        return weather_codes.get(code, 'Unknown')
