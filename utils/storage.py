"""
Storage utilities for managing user settings and location data
"""

import json
import os
from pathlib import Path
from typing import Dict, List, Optional


DATA_FILE = Path(__file__).parent.parent / 'data' / 'data.json'


def ensure_data_file():
    """Ensure data file exists with default structure"""
    if not DATA_FILE.exists():
        initialize_storage()


def initialize_storage():
    """Initialize the data storage file"""
    default_data = {
        'locations': {},
        'default_location': None,
        'settings': {
            'unit': 'C',
            'cache_duration': 3600
        }
    }
    save_data(default_data)


def load_data() -> Dict:
    """Load data from storage file"""
    ensure_data_file()
    try:
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        initialize_storage()
        return load_data()


def save_data(data: Dict):
    """Save data to storage file"""
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=2)


def add_location(name: str, city: Optional[str] = None, 
                coordinates: Optional[tuple] = None, zipcode: Optional[str] = None) -> bool:
    """Add a new location"""
    data = load_data()
    if name in data['locations']:
        return False
    
    location = {'name': name}
    if city:
        location['city'] = city
    if coordinates:
        location['lat'], location['lng'] = coordinates
    if zipcode:
        location['zip'] = zipcode
    
    data['locations'][name] = location
    save_data(data)
    return True


def remove_location(name: str) -> bool:
    """Remove a location"""
    data = load_data()
    if name not in data['locations']:
        return False
    
    del data['locations'][name]
    if data['default_location'] == name:
        data['default_location'] = None
    save_data(data)
    return True


def get_location(name: str) -> Optional[Dict]:
    """Get location details"""
    data = load_data()
    return data['locations'].get(name)


def get_all_locations() -> Dict:
    """Get all saved locations"""
    data = load_data()
    return data['locations']


def set_default_location(name: str) -> bool:
    """Set the default location"""
    data = load_data()
    if name not in data['locations']:
        return False
    
    data['default_location'] = name
    save_data(data)
    return True


def get_default_location() -> Optional[str]:
    """Get the default location"""
    data = load_data()
    return data['default_location']


def update_setting(key: str, value) -> bool:
    """Update a setting"""
    data = load_data()
    if 'settings' not in data:
        data['settings'] = {}
    
    data['settings'][key] = value
    save_data(data)
    return True


def get_setting(key: str, default=None):
    """Get a setting value"""
    data = load_data()
    return data.get('settings', {}).get(key, default)


def cache_weather(location: str, data: Dict):
    """Cache weather data for a location"""
    all_data = load_data()
    if 'cache' not in all_data:
        all_data['cache'] = {}
    
    all_data['cache'][location] = data
    save_data(all_data)


def get_cached_weather(location: str) -> Optional[Dict]:
    """Get cached weather data"""
    data = load_data()
    return data.get('cache', {}).get(location)
