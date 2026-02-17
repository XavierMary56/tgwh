#!/usr/bin/env python3
"""
City Collector - 城市收集器
A simple application to collect and manage city information.
"""

import json
import os
from typing import List, Optional, Dict


class City:
    """Represents a city with its attributes."""
    
    def __init__(self, name: str, country: str, population: Optional[int] = None, 
                 description: Optional[str] = None):
        self.name = name
        self.country = country
        self.population = population
        self.description = description
    
    def to_dict(self) -> Dict:
        """Convert city to dictionary."""
        return {
            'name': self.name,
            'country': self.country,
            'population': self.population,
            'description': self.description
        }
    
    @staticmethod
    def from_dict(data: Dict) -> 'City':
        """Create city from dictionary."""
        return City(
            name=data['name'],
            country=data['country'],
            population=data.get('population'),
            description=data.get('description')
        )
    
    def __str__(self) -> str:
        """String representation of the city."""
        info = f"{self.name}, {self.country}"
        if self.population:
            info += f" (Population: {self.population:,})"
        if self.description:
            info += f"\n  {self.description}"
        return info


class CityCollector:
    """Main class for managing the city collection."""
    
    def __init__(self, data_file: str = 'cities.json'):
        self.data_file = data_file
        self.cities: List[City] = []
        self.load_cities()
    
    def load_cities(self) -> None:
        """Load cities from JSON file."""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.cities = [City.from_dict(city_data) for city_data in data]
            except (json.JSONDecodeError, IOError) as e:
                print(f"Error loading cities: {e}")
                self.cities = []
        else:
            self.cities = []
    
    def save_cities(self) -> None:
        """Save cities to JSON file."""
        try:
            with open(self.data_file, 'w', encoding='utf-8') as f:
                data = [city.to_dict() for city in self.cities]
                json.dump(data, f, ensure_ascii=False, indent=2)
        except IOError as e:
            print(f"Error saving cities: {e}")
    
    def add_city(self, name: str, country: str, population: Optional[int] = None,
                 description: Optional[str] = None) -> City:
        """Add a new city to the collection."""
        city = City(name, country, population, description)
        self.cities.append(city)
        self.save_cities()
        return city
    
    def list_cities(self) -> List[City]:
        """Get all cities in the collection."""
        return self.cities
    
    def search_cities(self, query: str) -> List[City]:
        """Search cities by name or country."""
        query_lower = query.lower()
        return [
            city for city in self.cities
            if query_lower in city.name.lower() or query_lower in city.country.lower()
        ]
    
    def delete_city(self, name: str) -> bool:
        """Delete a city by name."""
        for i, city in enumerate(self.cities):
            if city.name.lower() == name.lower():
                del self.cities[i]
                self.save_cities()
                return True
        return False
    
    def get_city(self, name: str) -> Optional[City]:
        """Get a city by name."""
        for city in self.cities:
            if city.name.lower() == name.lower():
                return city
        return None
    
    def count(self) -> int:
        """Get the total number of cities."""
        return len(self.cities)


if __name__ == '__main__':
    # Simple test
    collector = CityCollector()
    print(f"City Collector loaded with {collector.count()} cities")
