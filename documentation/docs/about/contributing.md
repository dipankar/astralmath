# Contributing to AstroGuide

Thank you for your interest in contributing to AstroGuide! This guide will help you get started.

## Ways to Contribute

- **Bug Reports**: Found a bug? Open an issue
- **Feature Requests**: Have an idea? Share it
- **Code Contributions**: Fix bugs or add features
- **Documentation**: Improve guides and API docs
- **Testing**: Add test cases

## Development Setup

### 1. Fork and Clone

```bash
# Fork on GitHub, then clone your fork
git clone https://github.com/YOUR_USERNAME/astroguide.git
cd astroguide
```

### 2. Install Dependencies

```bash
# Backend
uv sync --all-extras

# Frontend (optional)
cd astroguide-ui
npm install
cd ..
```

### 3. Create a Branch

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/bug-description
```

## Code Standards

### Python

- Follow PEP 8 style guide
- Use type hints for function signatures
- Write docstrings for public functions
- Format with `black`
- Lint with `ruff`

```bash
# Format code
uv run black astroguide/

# Run linter
uv run ruff check astroguide/
```

### Example Code Style

```python
from typing import Optional, Dict, List
from datetime import datetime


def calculate_something(
    value: float,
    options: Optional[Dict[str, any]] = None
) -> List[float]:
    """
    Calculate something important.

    Args:
        value: The input value to process
        options: Optional configuration dictionary

    Returns:
        List of calculated values

    Raises:
        ValueError: If value is negative
    """
    if value < 0:
        raise ValueError("Value must be non-negative")

    # Implementation
    return [value * 2]
```

### JavaScript/Vue

- Use Composition API for Vue components
- Follow existing patterns in the codebase
- Use meaningful variable names

## Testing

### Run Tests

```bash
# All tests
uv run pytest

# Specific test file
uv run pytest tests/test_chart.py

# With coverage
uv run pytest --cov=astroguide
```

### Write Tests

Add tests for new functionality in `tests/`:

```python
# tests/test_new_feature.py
import pytest
from astroguide import VedicChart


def test_new_feature():
    """Test the new feature works correctly."""
    chart = VedicChart(...)
    result = chart.new_feature()

    assert result is not None
    assert result.value == expected_value
```

## Documentation

### Building Docs

```bash
cd documentation
pip install mkdocs-material mkdocstrings[python]
mkdocs serve
```

### Writing Docs

- Use clear, simple language
- Include code examples
- Link to related pages
- Test all code examples

## Pull Request Process

### 1. Before Submitting

- [ ] Tests pass locally
- [ ] Code is formatted
- [ ] Linter shows no errors
- [ ] Documentation updated (if needed)
- [ ] Commit messages are clear

### 2. Commit Messages

Use conventional commit format:

```
type(scope): description

[optional body]
```

Types:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation
- `style`: Formatting
- `refactor`: Code refactoring
- `test`: Adding tests
- `chore`: Maintenance

Examples:
```
feat(dasha): add pratyantardasha calculation
fix(chart): correct nakshatra pada calculation
docs(api): add missing parameter documentation
```

### 3. Create Pull Request

1. Push your branch to your fork
2. Open a PR against `main`
3. Fill in the PR template
4. Wait for review

### PR Template

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing
How was this tested?

## Checklist
- [ ] Tests added/updated
- [ ] Documentation updated
- [ ] Code formatted
```

## Project Structure

```
astroguide/
├── astroguide/           # Python package
│   ├── calculations/     # Pure calculation functions
│   ├── data/            # Static data definitions
│   ├── interpretations/ # Text interpretation
│   ├── services/        # Business logic
│   └── ...
├── astroguide-ui/       # Vue 3 frontend
├── tests/               # Test files
├── docs/                # Internal documentation
└── documentation/       # MkDocs user documentation
```

## Getting Help

- **Questions**: Open a GitHub Discussion
- **Bugs**: Open an Issue
- **Chat**: [GitHub Discussions](https://github.com/yourusername/astroguide/discussions)

## Code of Conduct

- Be respectful and inclusive
- Welcome newcomers
- Focus on constructive feedback
- Help others learn

## Recognition

Contributors are recognized in:
- GitHub contributors list
- Release notes
- Project documentation

Thank you for contributing to AstroGuide!
