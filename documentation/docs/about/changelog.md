# Changelog

All notable changes to AstralMath will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- MkDocs user-facing documentation
- Comprehensive API reference
- Tutorials for common use cases

## [0.1.0] - 2024-11-25

### Added

#### Core Library
- VedicChart class for birth chart generation
- Planet class with dignity calculations
- House class with signification data
- Nakshatra calculations with pada support
- Vimshottari Dasha system
- Ashtakavarga calculations
- Shadbala (planetary strength)
- Yoga detection (Raja, Dhana, Pancha Mahapurusha)
- Guna Milan compatibility scoring

#### CLI Application
- `astralmath chart` - Generate birth charts
- `astralmath planets` - View planetary positions
- `astralmath dashas` - View dasha periods
- `astralmath compatibility` - Calculate compatibility

#### Web API
- FastAPI-based REST endpoints
- `/chart` - Generate birth chart
- `/compatibility` - Calculate compatibility
- `/chart/interpretation` - AI-powered interpretations
- `/health` - Service health check
- Swagger/OpenAPI documentation

#### Web UI
- Vue 3 + Tailwind CSS interface
- Birth chart generator form
- Compatibility calculator
- Responsive design

#### AI Integration
- OpenAI GPT-powered interpretations
- Natural language chart analysis

### Technical

- Swiss Ephemeris integration via pyswisseph
- Lahiri ayanamsa support
- Placidus house system
- Timezone handling with pytz
- Pydantic request validation
- Service layer architecture
- ChartBuilder pattern

## Version History

### Semantic Versioning

We use semantic versioning:

- **MAJOR**: Breaking API changes
- **MINOR**: New features, backward compatible
- **PATCH**: Bug fixes, backward compatible

### Version Numbering

- `0.x.x` - Initial development, API may change
- `1.0.0` - First stable release (upcoming)

## Roadmap

### Planned Features

#### v0.2.0
- South Indian chart style
- Enhanced yoga detection
- Transit calculations
- Improved AI interpretations

#### v0.3.0
- Divisional charts (D-2 through D-60)
- Jaimini astrology support
- Ashtakavarga predictions
- Chart comparison tools

#### v1.0.0
- Stable API
- Comprehensive test coverage
- Production deployment guides
- Performance optimizations

## Migration Guides

### From 0.0.x to 0.1.0

No breaking changes - first public release.

## Deprecation Policy

- Features are deprecated with warnings for one minor version
- Deprecated features are removed in the next major version
- Migration guides provided for breaking changes

## Reporting Issues

Found a bug or have a feature request?

1. Check existing [GitHub Issues](https://github.com/yourusername/astralmath/issues)
2. Open a new issue with details
3. Include version number and steps to reproduce

## Credits

### Contributors

See [GitHub Contributors](https://github.com/yourusername/astralmath/graphs/contributors)

### Dependencies

- [Swiss Ephemeris](https://www.astro.com/swisseph/) - Astronomical calculations
- [FastAPI](https://fastapi.tiangolo.com/) - Web API framework
- [Vue.js](https://vuejs.org/) - Frontend framework
- [Tailwind CSS](https://tailwindcss.com/) - Styling
- [OpenAI](https://openai.com/) - AI interpretations
