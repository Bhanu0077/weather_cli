"""
Command to display current weather
"""

from utils.api import WeatherAPI
from utils import storage


def execute(args):
    """Execute current weather command"""
    
    location = args.location
    
    # Use default location if not specified
    if not location:
        location = storage.get_default_location()
        if not location:
            print("Error: No location specified and no default location set.")
            print("Use 'weather now <location>' or set a default with 'weather manage set-default <location>'")
            return
    
    api = WeatherAPI()
    weather = api.get_current_weather(location, args.unit)
    
    if not weather:
        print(f"Could not fetch weather for '{location}'")
        return
    
    # Display current weather
    current = weather['current']
    temp_symbol = '°C' if args.unit == 'C' else ('°F' if args.unit == 'F' else 'K')
    
    print(f"\n🌍 Weather for {location}")
    print(f"{'='*50}")
    print(f"🌡️  Temperature: {current['temperature']}{temp_symbol}")
    print(f"💨 Wind Speed: {current['wind_speed']} m/s")
    print(f"💧 Humidity: {current['humidity']}%")
    print(f"☁️  Condition: {current['description']}")
    
    if args.detailed:
        coords = weather['coordinates']
        print(f"\n📍 Coordinates: {coords['lat']:.2f}, {coords['lng']:.2f}")
        print(f"🌅 Day Time: {'Yes' if current['is_day'] else 'No'}")
    
    print()


__all__ = ['execute']
