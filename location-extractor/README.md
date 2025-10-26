# Location Extractor

A Python application that extracts location entities from text using SpaCy's Named Entity Recognition.

## Overview

This project identifies and extracts location names from natural language input. It uses SpaCy's pre-trained NER models to recognize geographical entities like cities, countries, and regions.

## Project Structure

```
location-extractor/
├── location_extractor.py       # Core extraction logic
├── main.py                      # CLI interface
├── requirements.txt             # Dependencies
├── README.md                    
└── tests/
    ├── __init__.py
    └── test_location_extractor.py
```

## Setup

**Requirements:**
- Python 3.7+
- pip

**Installation:**

```bash
# Clone and navigate to project
cd location-extractor

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Download SpaCy model
python -m spacy download en_core_web_sm
```

## Usage

**Basic:**
```bash
python main.py "Find apartments in Mumbai and Delhi"
# Output: Locations: Mumbai, Delhi
```

**Detailed output:**
```bash
python main.py "Properties in Pune and Bangalore" --detailed
```

**Interactive mode:**
```bash
python main.py --interactive
```

**Programmatic usage:**
```python
from location_extractor import LocationExtractor

extractor = LocationExtractor()
locations = extractor.extract_locations("Visit Paris and London")
print(locations)  # ['Paris', 'London']
```

## Running Tests

```bash
# Run all tests
python -m pytest tests/ -v

# With coverage
python -m pytest tests/ --cov=location_extractor
```

## Implementation Details

The `LocationExtractor` class provides three methods:

- `extract_locations(text)` - Returns list of location names
- `extract_locations_with_details(text)` - Returns locations with metadata (position, type)
- `get_unique_locations(text)` - Returns set of unique locations

The application filters for GPE (Geopolitical Entity) and LOC (Location) entity types from SpaCy's output. Duplicates are automatically removed while preserving order.

## Notes

- The small model (`en_core_web_sm`) works well for major cities and countries
- Lesser-known localities may not be recognized
- For better accuracy, consider using `en_core_web_md` or `en_core_web_lg`
- Input is assumed to be spelled correctly

## Testing Approach

Tests include both integration tests with the actual SpaCy model and unit tests with mocked dependencies. This ensures tests can run even without the model installed and validates the core logic independently.

## Dependencies

- spacy (>=3.0.0)
- pytest (>=7.0.0)
- pytest-cov (>=4.0.0)

## Common Issues

**"Model not found" error:**
```bash
python -m spacy download en_core_web_sm
```

**Locations not detected:**
Try well-known cities first. SpaCy's training data may not include all local place names.

## Examples

```bash
python main.py "Travel from New York to Tokyo"
# Locations: New York, Tokyo

python main.py "Compare Mumbai, Delhi and Bangalore"
# Locations: Mumbai, Delhi, Bangalore
```