# AstroGuide Testing Documentation

## Overview

The AstroGuide project includes a comprehensive testing suite that covers core functionality, API endpoints, and compatibility calculations. All tests are organized in the `tests/` directory with proper import paths and pytest integration.

## Test Structure

```
tests/
├── __init__.py                    # Package initialization
├── test_chart_generation.py      # Birth chart generation tests
├── test_compatibility.py         # Compatibility calculation tests
├── test_api_endpoints.py         # Web API endpoint tests
└── test_chart.png               # Test chart visualization output
```

## Test Categories

### 1. Chart Generation Tests (`test_chart_generation.py`)

Tests the core functionality of Vedic birth chart generation:

- **Basic Chart Creation**: Validates chart object creation with valid parameters
- **Planet Positions**: Ensures all 9 planets have valid positions and properties
- **House Calculations**: Verifies 12 houses are calculated correctly
- **Dasha Calculations**: Tests Vimshottari dasha period calculations
- **Yoga Detection**: Validates planetary combination detection
- **Aspect Calculations**: Tests planetary aspect calculations

#### Key Test Cases:
```python
def test_basic_chart_creation()     # Chart object validation
def test_planet_positions()         # Planet longitude, sign, house validation
def test_houses_calculation()       # House cusp calculations
def test_dasha_calculation()        # Dasha period generation
def test_yoga_detection()           # Yoga combination detection
def test_aspects_calculation()      # Planetary aspect calculations
```

### 2. Compatibility Tests (`test_compatibility.py`)

Tests relationship compatibility calculations using traditional Vedic methods:

- **Basic Compatibility**: Tests Guna Milan calculation
- **Detailed Scores**: Validates Ashtakoota breakdown
- **Self Compatibility**: Ensures chart compatibility with itself
- **Multiple Calculations**: Tests consistency across multiple runs
- **Symmetry**: Verifies order independence in compatibility

#### Key Test Cases:
```python
def test_compatibility_calculation()      # Basic compatibility scoring
def test_compatibility_detailed_scores()  # Ashtakoota category breakdown
def test_compatibility_self()            # Self-compatibility validation
def test_compatibility_symmetry()        # Order independence testing
```

### 3. API Endpoint Tests (`test_api_endpoints.py`)

Tests the FastAPI web service endpoints:

- **Health Check**: Validates service availability
- **Chart Generation**: Tests POST /chart endpoint
- **Compatibility**: Tests POST /compatibility endpoint
- **Error Handling**: Validates proper error responses
- **Data Validation**: Tests input parameter validation

#### Key Test Cases:
```python
async def test_health_endpoint()           # Service health check
async def test_chart_endpoint()            # Chart generation API
async def test_compatibility_endpoint()    # Compatibility calculation API
async def test_chart_endpoint_invalid_data() # Error handling validation
```

## Running Tests

### Prerequisites

1. **Python Environment**: Ensure Python 3.11+ is installed
2. **Dependencies**: Install test dependencies
3. **AstroGuide Package**: Install the main package

```bash
# Install dependencies
uv sync --all-extras

# Or with pip
pip install -e .
pip install pytest pytest-cov pytest-asyncio
```

### Test Execution

#### Run All Tests
```bash
# Using pytest
pytest tests/

# With coverage
pytest tests/ --cov=astroguide --cov-report=html

# Verbose output
pytest tests/ -v
```

#### Run Specific Test Categories
```bash
# Chart generation tests only
pytest tests/test_chart_generation.py

# Compatibility tests only
pytest tests/test_compatibility.py

# API tests only (requires running web service)
pytest tests/test_api_endpoints.py
```

#### Manual Test Execution
```bash
# Run individual test files as scripts
cd tests/
python test_chart_generation.py
python test_compatibility.py

# For API tests (ensure web service is running)
python test_api_endpoints.py
```

### Web Service Testing

API endpoint tests require the AstroGuide web service to be running:

```bash
# Terminal 1: Start the web service
uv run uvicorn astroguide.web:app --host 0.0.0.0 --port 8000

# Terminal 2: Run API tests
pytest tests/test_api_endpoints.py
```

## Test Data and Fixtures

### Standard Test Data

All tests use consistent test data for reproducible results:

**Person 1 (Delhi)**:
- Date: May 15, 1990, 14:30 IST
- Location: 28.6139°N, 77.2090°E (New Delhi)
- Timezone: Asia/Kolkata

**Person 2 (Mumbai)**:
- Date: August 20, 1992, 10:00 IST
- Location: 19.0760°N, 72.8777°E (Mumbai)
- Timezone: Asia/Kolkata

### Test Fixtures

Tests include setup methods for consistent data initialization:

```python
def setup_method(self):
    """Set up test data for each test method."""
    self.date1 = datetime(1990, 5, 15, 14, 30, tzinfo=pytz.timezone('Asia/Kolkata'))
    self.chart1 = VedicChart(self.date1, 28.6139, 77.2090, 'Asia/Kolkata')
```

## Test Validation Criteria

### Chart Generation Validation

- **Ascendant**: Must be between 0° and 360°
- **Planets**: All 9 planets (SU, MO, MA, ME, JU, VE, SA, RA, KE) present
- **Signs**: All planetary signs between 1-12
- **Houses**: All planetary houses between 1-12
- **Dashas**: Non-empty dasha period list
- **Aspects**: Valid aspect list (can be empty)

### Compatibility Validation

- **Total Score**: Between 0 and 36 points
- **Categories**: Valid Ashtakoota categories when present
- **Consistency**: Same results for repeated calculations
- **Symmetry**: Order-independent results

### API Validation

- **HTTP Status**: Correct status codes (200, 422, 500)
- **Response Format**: Valid JSON structure
- **Required Fields**: All expected fields present
- **Data Types**: Correct data types for all fields

## Error Handling Testing

### Invalid Input Testing

Tests validate proper error handling for:

- Invalid dates (February 30th, month 13, etc.)
- Invalid coordinates (latitude > 90°, longitude > 180°)
- Invalid timezones
- Missing required fields
- Wrong data types

### Service Unavailable Testing

API tests handle scenarios where:

- Web service is not running
- Network connectivity issues
- Service errors and timeouts
- Invalid API responses

## Performance Testing

### Execution Time Validation

Tests monitor execution time for:

- Chart generation: < 1 second for typical charts
- Compatibility calculation: < 2 seconds for full analysis
- API responses: < 5 seconds including network overhead

### Memory Usage Testing

Tests validate reasonable memory usage:

- Chart objects: < 1MB per chart
- Multiple calculations: No memory leaks
- Large batch processing: Stable memory footprint

## Continuous Integration

### GitHub Actions Integration

Tests are designed for CI/CD integration:

```yaml
# Example GitHub Actions workflow
- name: Run Tests
  run: |
    uv sync --all-extras
    pytest tests/ --cov=astroguide
```

### Test Coverage Goals

- **Core Library**: > 90% coverage
- **API Endpoints**: > 85% coverage
- **Error Handling**: > 80% coverage
- **Overall Project**: > 85% coverage

## Test Development Guidelines

### Writing New Tests

1. **Follow Naming Convention**: `test_<functionality>.py`
2. **Use Class Organization**: Group related tests in classes
3. **Include Docstrings**: Document test purpose and expectations
4. **Use Fixtures**: Set up consistent test data
5. **Validate Thoroughly**: Test both success and failure cases

### Test Best Practices

1. **Isolation**: Tests should not depend on each other
2. **Repeatability**: Same results every time
3. **Clear Assertions**: Specific and meaningful assertions
4. **Edge Cases**: Test boundary conditions
5. **Error Scenarios**: Test error handling paths

## Troubleshooting

### Common Issues

1. **Import Errors**: Ensure PYTHONPATH includes project root
2. **API Test Failures**: Verify web service is running on port 8000
3. **Timezone Issues**: Use consistent timezone handling in tests
4. **Swiss Ephemeris**: Ensure astronomical library is properly installed

### Debug Mode

Run tests with debugging enabled:

```bash
# Verbose pytest output
pytest tests/ -v -s

# Python debugging
python -m pdb tests/test_chart_generation.py
```

## Test Reporting

### Coverage Reports

Generate comprehensive coverage reports:

```bash
# HTML coverage report
pytest tests/ --cov=astroguide --cov-report=html

# Terminal coverage report
pytest tests/ --cov=astroguide --cov-report=term-missing
```

### Test Results Export

Export test results for analysis:

```bash
# JUnit XML format
pytest tests/ --junitxml=test-results.xml

# JSON format
pytest tests/ --json-report --json-report-file=test-results.json
```

This comprehensive testing suite ensures the reliability, accuracy, and performance of the AstroGuide Vedic astrology calculations across all components and interfaces.