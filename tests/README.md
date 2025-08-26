# AstroGuide Tests

This directory contains tests for the AstroGuide library.

## Test Structure

```
tests/
├── __init__.py
├── test_chart.py
├── test_planets.py
├── test_houses.py
├── test_nakshatras.py
├── test_aspects.py
├── test_dashas.py
├── test_yoga.py
├── test_compatibility.py
├── test_drawing.py
├── test_interpretation.py
├── test_jaimini.py
├── test_utils.py
├── test_real_time_astronomy.py
└── test_llm_interface.py
```

## Running Tests

To run the tests, use pytest:

```bash
pytest
```

Or to run tests with coverage:

```bash
pytest --cov=astroguide
```