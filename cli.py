#!/usr/bin/env python3
"""
CLI interface for City Collector - 城市收集器
"""

import argparse
import sys
from city_collector import CityCollector


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description='City Collector - 城市收集器: Collect and manage city information',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  # Add a new city
  python cli.py add "New York" "USA" --population 8336817 --description "The Big Apple"
  
  # List all cities
  python cli.py list
  
  # Search for cities
  python cli.py search "USA"
  
  # Delete a city
  python cli.py delete "New York"
        '''
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Add command
    add_parser = subparsers.add_parser('add', help='Add a new city')
    add_parser.add_argument('name', help='City name')
    add_parser.add_argument('country', help='Country name')
    add_parser.add_argument('--population', type=int, help='Population')
    add_parser.add_argument('--description', help='City description')
    
    # List command
    subparsers.add_parser('list', help='List all cities')
    
    # Search command
    search_parser = subparsers.add_parser('search', help='Search cities')
    search_parser.add_argument('query', help='Search query')
    
    # Delete command
    delete_parser = subparsers.add_parser('delete', help='Delete a city')
    delete_parser.add_argument('name', help='City name to delete')
    
    # Get command
    get_parser = subparsers.add_parser('get', help='Get details of a specific city')
    get_parser.add_argument('name', help='City name')
    
    # Count command
    subparsers.add_parser('count', help='Get total number of cities')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return 0
    
    collector = CityCollector()
    
    if args.command == 'add':
        city = collector.add_city(
            args.name,
            args.country,
            args.population,
            args.description
        )
        print(f"✓ Added city: {city}")
        
    elif args.command == 'list':
        cities = collector.list_cities()
        if not cities:
            print("No cities in collection.")
        else:
            print(f"Total cities: {len(cities)}\n")
            for i, city in enumerate(cities, 1):
                print(f"{i}. {city}")
                
    elif args.command == 'search':
        cities = collector.search_cities(args.query)
        if not cities:
            print(f"No cities found matching '{args.query}'")
        else:
            print(f"Found {len(cities)} city/cities:\n")
            for i, city in enumerate(cities, 1):
                print(f"{i}. {city}")
                
    elif args.command == 'delete':
        if collector.delete_city(args.name):
            print(f"✓ Deleted city: {args.name}")
        else:
            print(f"✗ City not found: {args.name}")
            return 1
            
    elif args.command == 'get':
        city = collector.get_city(args.name)
        if city:
            print(city)
        else:
            print(f"✗ City not found: {args.name}")
            return 1
            
    elif args.command == 'count':
        count = collector.count()
        print(f"Total cities: {count}")
    
    return 0


if __name__ == '__main__':
    sys.exit(main())
