# City Collector - 城市收集器

A simple Python application to collect and manage information about cities around the world.

## Features

- ✨ Add cities with details (name, country, population, description)
- 📋 List all collected cities
- 🔍 Search cities by name or country
- 🗑️ Delete cities from collection
- 💾 Automatic data persistence (JSON storage)
- 🌍 Full Unicode support (supports city names in any language)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/XavierMary56/tgwh.git
cd tgwh
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Command Line Interface

#### Add a city
```bash
python cli.py add "Tokyo" "Japan" --population 13960000 --description "Capital of Japan"
```

#### List all cities
```bash
python cli.py list
```

#### Search for cities
```bash
python cli.py search "Japan"
```

#### Get details of a specific city
```bash
python cli.py get "Tokyo"
```

#### Delete a city
```bash
python cli.py delete "Tokyo"
```

#### Count total cities
```bash
python cli.py count
```

### Python API

```python
from city_collector import CityCollector

# Create a collector instance
collector = CityCollector()

# Add a city
city = collector.add_city("Paris", "France", 2161000, "The City of Light")

# List all cities
cities = collector.list_cities()
for city in cities:
    print(city)

# Search cities
results = collector.search_cities("France")

# Get a specific city
city = collector.get_city("Paris")

# Delete a city
collector.delete_city("Paris")

# Count cities
total = collector.count()
```

## Examples

```bash
# Add some famous cities
python cli.py add "New York" "USA" --population 8336817 --description "The Big Apple"
python cli.py add "London" "UK" --population 9002488 --description "Capital of England"
python cli.py add "北京" "中国" --population 21540000 --description "中国首都"
python cli.py add "Paris" "France" --population 2161000 --description "The City of Light"

# List all cities
python cli.py list

# Search for cities in USA
python cli.py search "USA"

# Get details about London
python cli.py get "London"

# Count total cities
python cli.py count

# Delete a city
python cli.py delete "Paris"
```

## Running Tests

Run the test suite:
```bash
pytest test_city_collector.py -v
```

## Data Storage

Cities are stored in a JSON file (`cities.json`) in the current directory. The data is automatically saved when you add or delete cities.

## License

This project is open source and available for educational purposes.