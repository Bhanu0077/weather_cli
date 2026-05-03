"""
Command to manage locations and settings
"""

from utils import storage


def execute(args):
    """Execute manage command"""
    
    if not args.action:
        print("Usage: weather manage [list|add|remove|set-default]")
        return
    
    if args.action == 'list':
        list_locations()
    
    elif args.action == 'add':
        add_location(args)
    
    elif args.action == 'remove':
        remove_location(args.name)
    
    elif args.action == 'set-default':
        set_default(args.name)


def list_locations():
    """List all saved locations"""
    locations = storage.get_all_locations()
    default = storage.get_default_location()
    
    if not locations:
        print("No locations saved yet.")
        print("Add a location with: weather manage add <name> --coord <lat,lng>")
        return
    
    print("\n📍 Saved Locations")
    print(f"{'='*50}")
    
    for name, loc in locations.items():
        default_marker = "⭐ " if name == default else "   "
        print(f"{default_marker}{name}")
        
        if 'city' in loc:
            print(f"       City: {loc['city']}")
        if 'lat' in loc and 'lng' in loc:
            print(f"       Coordinates: {loc['lat']}, {loc['lng']}")
        if 'zip' in loc:
            print(f"       ZIP: {loc['zip']}")
    
    if default:
        print(f"\n✓ Default location: {default}")
    else:
        print("\n⚠ No default location set")
    
    print()


def add_location(args):
    """Add a new location"""
    name = args.name
    
    # Validate input
    if not name:
        print("Error: Location name is required")
        return
    
    # Parse coordinates or other location data
    if args.coord:
        try:
            lat, lng = map(float, args.coord.split(','))
            success = storage.add_location(name, coordinates=(lat, lng))
        except ValueError:
            print("Error: Coordinates must be in format 'lat,lng' (e.g., '40.7128,-74.0060')")
            return
    elif args.zip:
        success = storage.add_location(name, zipcode=args.zip)
    else:
        # Try as city name
        success = storage.add_location(name, city=name)
    
    if success:
        print(f"✓ Location '{name}' added successfully")
    else:
        print(f"Error: Location '{name}' already exists")


def remove_location(name: str):
    """Remove a location"""
    if storage.remove_location(name):
        print(f"✓ Location '{name}' removed successfully")
    else:
        print(f"Error: Location '{name}' not found")


def set_default(name: str):
    """Set default location"""
    if storage.set_default_location(name):
        print(f"✓ Default location set to '{name}'")
    else:
        print(f"Error: Location '{name}' not found")


__all__ = ['execute']
