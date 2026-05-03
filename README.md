# Advanced Weather CLI Tool

A comprehensive command-line interface for checking weather information with support for multiple locations, caching, and detailed forecasts.

## Features

✨ **Core Features:**
- 🌡️ Current weather display with temperature, humidity, wind speed, and conditions
- 📅 Weather forecasts for up to 14 days
- 📍 Multiple location management with default location support
- 💾 Automatic caching of weather data (1-hour default)
- 🔄 Temperature unit conversion (Celsius, Fahrenheit, Kelvin)
- 🌍 Location search by city name, coordinates, or ZIP code
- ⏰ Optional hourly forecast data

## Installation

```bash
# Clone or navigate to the project directory
cd weather_cli

# No additional dependencies required (uses built-in Python modules)
# Compatible with Python 3.7+
```

## Usage

### Check Current Weather

```bash
# Show current weather for a location
python main.py now "New York"

# Show detailed information
python main.py now "London" -d

# Use different temperature units
python main.py now "Paris" -u F      # Fahrenheit
python main.py now "Tokyo" -u K      # Kelvin
```

### Weather Forecast

```bash
# 5-day forecast (default)
python main.py forecast "Berlin"

# 10-day forecast
python main.py forecast "Sydney" -d 10

# With hourly data
python main.py forecast "Toronto" --hourly

# Custom temperature unit
python main.py forecast "Madrid" -u F
```

### Manage Locations

```bash
# List all saved locations
python main.py manage list

# Add a new location by name
python main.py manage add "Paris"

# Add location with coordinates
python main.py manage add "Mountain Peak" --coord "35.9,-107.5"

# Add location by ZIP code
python main.py manage add "Zip Location" --zip "10001"

# Set default location (used when no location specified)
python main.py manage set-default "New York"

# Remove a location
python main.py manage remove "Old Location"
```

### Use Default Location

```bash
# Uses default location if set
python main.py now
python main.py forecast

# Check which location is default
python main.py manage list
```

## Data Files

- **data/data.json** - Stores locations, default location, settings, and cache
- **commands/** - Command implementations (now, forecast, manage)
- **utils/** - Utility modules (api, cache, storage)

## API Information

Uses the **Open-Meteo Weather API** (free, no authentication required):
- Provides accurate weather data worldwide
- No API key needed
- Rate limiting: 10,000 requests per day for free tier

## File Structure

```
weather_cli/
├── main.py              # CLI entry point with argument parsing
├── commands/
│   ├── now.py          # Current weather command
│   ├── forecast.py     # Forecast command
│   └── manage.py       # Location management command
├── utils/
│   ├── api.py          # Weather API interface
│   ├── cache.py        # Caching functionality
│   └── storage.py      # Data persistence
└── data/
    └── data.json       # Application data store
```

## Command Reference

| Command | Purpose |
|---------|---------|
| `now [location]` | Show current weather |
| `forecast [location]` | Show weather forecast |
| `manage list` | List saved locations |
| `manage add` | Add new location |
| `manage remove` | Delete location |
| `manage set-default` | Set default location |

## Options

| Option | Shorthand | Description |
|--------|-----------|-------------|
| `--unit` | `-u` | Temperature unit: C, F, K |
| `--days` | `-d` | Forecast days (1-14) |
| `--detailed` | `-d` | Show detailed current weather info |
| `--hourly` | - | Include hourly forecast data |
| `--coord` | - | Coordinates (lat,lng) |
| `--zip` | - | ZIP/postal code |

## Examples

```bash
# Quick weather check for default location
python main.py now

# Detailed forecast in Fahrenheit
python main.py forecast "San Francisco" -u F -d 7

# Add and set a new home location
python main.py manage add "Home" --coord "40.7128,-74.0060"
python main.py manage set-default "Home"

# Check current weather
python main.py now
```

## Troubleshooting

### Location Not Found
- Ensure location name is correct (city names work best)
- Try using coordinates format: "lat,lng"
- ZIP codes may have limited support

### No Internet Connection
- Cached weather data will be used if available (1-hour cache)
- Clear cache with: `python main.py manage clear`

### API Errors
- Check your internet connection
- Verify Open-Meteo API is accessible
- Rate limits shouldn't apply for personal use

## Requirements

- Python 3.7 or higher
- Internet connection for live weather data
- No external dependencies

## License

Free to use and modify for personal projects.

## Future Enhancements

- 🎨 Colored output for better readability
- 📊 Weather alerts and warnings
- 📈 Historical weather data
- 🗺️ Multiple location quick view
- ⚙️ Custom cache duration settings
- 🌙 Weather descriptions with emojis
- 📱 API server mode