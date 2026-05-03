"""
Command to display weather forecast
"""

from utils.api import WeatherAPI
from utils import storage


def execute(args):
    """Execute forecast command"""
    
    location = args.location
    
    # Use default location if not specified
    if not location:
        location = storage.get_default_location()
        if not location:
            print("Error: No location specified and no default location set.")
            print("Use 'weather forecast <location>' or set a default with 'weather manage set-default <location>'")
            return
    
    api = WeatherAPI()
    forecast = api.get_forecast(location, args.days, args.unit, args.hourly)
    
    if not forecast:
        print(f"Could not fetch forecast for '{location}'")
        return
    
    # Display forecast
    temp_symbol = '°C' if args.unit == 'C' else ('°F' if args.unit == 'F' else 'K')
    
    print(f"\n📅 Weather Forecast for {location}")
    print(f"{'='*70}")
    
    for day in forecast['daily']:
        print(f"\n📆 {day['date']}")
        print(f"  High: {day['temp_max']}{temp_symbol} | Low: {day['temp_min']}{temp_symbol}")
        print(f"  Condition: {day['description']}")
        print(f"  Precipitation: {day['precipitation']}mm")
    
    if args.hourly and 'hourly' in forecast:
        print(f"\n\n⏰ Hourly Forecast Available")
        print(f"  Total data points: {len(forecast['hourly'].get('time', []))}")
    
    print()


__all__ = ['execute']
