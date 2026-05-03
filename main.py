#!/usr/bin/env python3
"""
Advanced Weather CLI Tool
A comprehensive command-line interface for weather information
"""

import argparse
import sys
from commands import now, forecast, manage


def main():
    parser = argparse.ArgumentParser(
        description='Advanced Weather CLI Tool',
        prog='weather'
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Current weather command
    now_parser = subparsers.add_parser('now', help='Show current weather')
    now_parser.add_argument('location', nargs='?', help='Location (city, lat,lng, or zip)')
    now_parser.add_argument('-u', '--unit', choices=['C', 'F', 'K'], default='C', 
                           help='Temperature unit (C/F/K)')
    now_parser.add_argument('-d', '--detailed', action='store_true', 
                           help='Show detailed information')
    now_parser.set_defaults(func=now.execute)
    
    # Forecast command
    forecast_parser = subparsers.add_parser('forecast', help='Show weather forecast')
    forecast_parser.add_argument('location', nargs='?', help='Location (city, lat,lng, or zip)')
    forecast_parser.add_argument('-d', '--days', type=int, default=5, 
                                help='Number of days to forecast (1-14)')
    forecast_parser.add_argument('-u', '--unit', choices=['C', 'F', 'K'], default='C',
                                help='Temperature unit (C/F/K)')
    forecast_parser.add_argument('--hourly', action='store_true',
                                help='Show hourly forecast')
    forecast_parser.set_defaults(func=forecast.execute)
    
    # Manage command
    manage_parser = subparsers.add_parser('manage', help='Manage locations and settings')
    manage_subparsers = manage_parser.add_subparsers(dest='action')
    
    manage_subparsers.add_parser('list', help='List saved locations')
    
    add_parser = manage_subparsers.add_parser('add', help='Add a new location')
    add_parser.add_argument('name', help='Location name')
    add_parser.add_argument('--coord', help='Coordinates (lat,lng)')
    add_parser.add_argument('--zip', help='ZIP code')
    
    remove_parser = manage_subparsers.add_parser('remove', help='Remove a location')
    remove_parser.add_argument('name', help='Location name')
    
    set_parser = manage_subparsers.add_parser('set-default', help='Set default location')
    set_parser.add_argument('name', help='Location name')
    
    manage_parser.set_defaults(func=manage.execute)
    
    # Parse arguments
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    try:
        args.func(args)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
