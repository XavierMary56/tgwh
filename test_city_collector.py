#!/usr/bin/env python3
"""
Tests for City Collector - 城市收集器
"""

import pytest
import os
import json
import tempfile
from city_collector import City, CityCollector


class TestCity:
    """Tests for the City class."""
    
    def test_city_creation(self):
        """Test creating a city."""
        city = City("Tokyo", "Japan", 13960000, "Capital of Japan")
        assert city.name == "Tokyo"
        assert city.country == "Japan"
        assert city.population == 13960000
        assert city.description == "Capital of Japan"
    
    def test_city_creation_minimal(self):
        """Test creating a city with minimal information."""
        city = City("Paris", "France")
        assert city.name == "Paris"
        assert city.country == "France"
        assert city.population is None
        assert city.description is None
    
    def test_city_to_dict(self):
        """Test converting city to dictionary."""
        city = City("London", "UK", 9000000, "Historic city")
        data = city.to_dict()
        assert data == {
            'name': 'London',
            'country': 'UK',
            'population': 9000000,
            'description': 'Historic city'
        }
    
    def test_city_from_dict(self):
        """Test creating city from dictionary."""
        data = {
            'name': 'Berlin',
            'country': 'Germany',
            'population': 3645000,
            'description': 'Capital of Germany'
        }
        city = City.from_dict(data)
        assert city.name == 'Berlin'
        assert city.country == 'Germany'
        assert city.population == 3645000
        assert city.description == 'Capital of Germany'
    
    def test_city_str(self):
        """Test string representation of city."""
        city = City("Rome", "Italy", 2870000, "Ancient city")
        result = str(city)
        assert "Rome" in result
        assert "Italy" in result
        assert "2,870,000" in result
        assert "Ancient city" in result


class TestCityCollector:
    """Tests for the CityCollector class."""
    
    @pytest.fixture
    def temp_file(self):
        """Create a temporary file for testing."""
        fd, path = tempfile.mkstemp(suffix='.json')
        os.close(fd)
        yield path
        if os.path.exists(path):
            os.remove(path)
    
    @pytest.fixture
    def collector(self, temp_file):
        """Create a CityCollector instance with a temporary file."""
        return CityCollector(temp_file)
    
    def test_collector_creation(self, collector):
        """Test creating a collector."""
        assert collector is not None
        assert collector.cities == []
        assert collector.count() == 0
    
    def test_add_city(self, collector):
        """Test adding a city."""
        city = collector.add_city("Madrid", "Spain", 3223000, "Capital of Spain")
        assert city.name == "Madrid"
        assert collector.count() == 1
        assert city in collector.cities
    
    def test_add_multiple_cities(self, collector):
        """Test adding multiple cities."""
        collector.add_city("Barcelona", "Spain")
        collector.add_city("Valencia", "Spain")
        collector.add_city("Seville", "Spain")
        assert collector.count() == 3
    
    def test_list_cities(self, collector):
        """Test listing cities."""
        collector.add_city("Athens", "Greece")
        collector.add_city("Sparta", "Greece")
        cities = collector.list_cities()
        assert len(cities) == 2
        assert cities[0].name == "Athens"
        assert cities[1].name == "Sparta"
    
    def test_search_cities_by_name(self, collector):
        """Test searching cities by name."""
        collector.add_city("New York", "USA")
        collector.add_city("New Orleans", "USA")
        collector.add_city("York", "UK")
        
        results = collector.search_cities("York")
        assert len(results) == 2
        assert all("york" in city.name.lower() for city in results)
    
    def test_search_cities_by_country(self, collector):
        """Test searching cities by country."""
        collector.add_city("Sydney", "Australia")
        collector.add_city("Melbourne", "Australia")
        collector.add_city("Brisbane", "Australia")
        collector.add_city("Auckland", "New Zealand")
        
        results = collector.search_cities("Australia")
        assert len(results) == 3
        assert all(city.country == "Australia" for city in results)
    
    def test_search_cities_case_insensitive(self, collector):
        """Test that search is case-insensitive."""
        collector.add_city("Toronto", "Canada")
        
        results = collector.search_cities("toronto")
        assert len(results) == 1
        
        results = collector.search_cities("CANADA")
        assert len(results) == 1
    
    def test_delete_city(self, collector):
        """Test deleting a city."""
        collector.add_city("Dublin", "Ireland")
        collector.add_city("Cork", "Ireland")
        
        assert collector.count() == 2
        result = collector.delete_city("Dublin")
        assert result is True
        assert collector.count() == 1
        assert collector.get_city("Dublin") is None
    
    def test_delete_nonexistent_city(self, collector):
        """Test deleting a city that doesn't exist."""
        collector.add_city("Prague", "Czech Republic")
        result = collector.delete_city("Vienna")
        assert result is False
        assert collector.count() == 1
    
    def test_delete_city_case_insensitive(self, collector):
        """Test that delete is case-insensitive."""
        collector.add_city("Amsterdam", "Netherlands")
        result = collector.delete_city("amsterdam")
        assert result is True
        assert collector.count() == 0
    
    def test_get_city(self, collector):
        """Test getting a city by name."""
        collector.add_city("Brussels", "Belgium", 1200000)
        city = collector.get_city("Brussels")
        assert city is not None
        assert city.name == "Brussels"
        assert city.population == 1200000
    
    def test_get_nonexistent_city(self, collector):
        """Test getting a city that doesn't exist."""
        city = collector.get_city("Atlantis")
        assert city is None
    
    def test_get_city_case_insensitive(self, collector):
        """Test that get is case-insensitive."""
        collector.add_city("Copenhagen", "Denmark")
        city = collector.get_city("copenhagen")
        assert city is not None
        assert city.name == "Copenhagen"
    
    def test_persistence(self, temp_file):
        """Test that cities are persisted to file."""
        # Create collector and add cities
        collector1 = CityCollector(temp_file)
        collector1.add_city("Stockholm", "Sweden", 975000)
        collector1.add_city("Oslo", "Norway", 693000)
        
        # Create a new collector instance with the same file
        collector2 = CityCollector(temp_file)
        assert collector2.count() == 2
        
        city = collector2.get_city("Stockholm")
        assert city is not None
        assert city.population == 975000
    
    def test_save_and_load_unicode(self, temp_file):
        """Test saving and loading cities with Unicode characters."""
        collector1 = CityCollector(temp_file)
        collector1.add_city("北京", "中国", 21540000, "中国首都")
        collector1.add_city("东京", "日本", 13960000, "日本首都")
        
        collector2 = CityCollector(temp_file)
        assert collector2.count() == 2
        
        city = collector2.get_city("北京")
        assert city is not None
        assert city.country == "中国"
        assert city.description == "中国首都"
    
    def test_empty_search(self, collector):
        """Test search with no results."""
        collector.add_city("Lisbon", "Portugal")
        results = collector.search_cities("France")
        assert len(results) == 0
    
    def test_count(self, collector):
        """Test counting cities."""
        assert collector.count() == 0
        collector.add_city("Warsaw", "Poland")
        assert collector.count() == 1
        collector.add_city("Krakow", "Poland")
        assert collector.count() == 2
        collector.delete_city("Warsaw")
        assert collector.count() == 1


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
