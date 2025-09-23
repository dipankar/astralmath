# AstroGuide Web UI

Modern Vue 3 + Skeleton UI + Tailwind CSS web interface for AstroGuide Vedic astrology calculations.

## 🚀 Features

- **Modern Stack**: Vue 3 with Composition API, Vite, and Tailwind CSS
- **Responsive Design**: Beautiful, mobile-first design with Skeleton UI components
- **Dark/Light Theme**: Built-in theme switching with system preference detection
- **Interactive Forms**: Real-time validation and user-friendly birth data inputs
- **Professional Charts**: Generate detailed Vedic birth charts with interpretations
- **Compatibility Analysis**: Advanced relationship compatibility using Guna Milan
- **API Integration**: Seamless connection to AstroGuide Python backend

## 📦 Quick Start

### Prerequisites
- Node.js 16+
- AstroGuide API server running on http://localhost:8000

### Installation

```bash
# Install dependencies
npm install

# Start development server
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview
```

## 🏗️ Architecture

### Technology Stack
- **Vue 3**: Progressive JavaScript framework with Composition API
- **Vite**: Next-generation frontend build tool
- **Tailwind CSS**: Utility-first CSS framework
- **Skeleton UI**: Modern component library for Svelte/Vue
- **Vue Router**: Official routing library
- **Axios**: HTTP client for API communication

### Project Structure
```
src/
├── components/          # Reusable Vue components
│   └── PersonForm.vue   # Birth data input form
├── composables/         # Vue composition functions
│   └── useNotifications.js
├── services/            # API and external services
│   └── api.js          # AstroGuide API client
├── views/              # Page components
│   ├── Home.vue        # Landing page
│   ├── Chart.vue       # Birth chart generator
│   ├── Compatibility.vue # Compatibility analysis
│   └── About.vue       # About page
├── App.vue             # Root component
├── main.js             # Application entry point
└── app.css             # Global styles and theme
```

## 🎨 UI Features

### Design System
- **Skeleton UI Components**: Professional, accessible components
- **Tailwind CSS**: Utility-first styling with custom color scheme
- **Responsive Layout**: Mobile-first design that works on all devices
- **Dark/Light Themes**: Automatic theme detection with manual override
- **Custom Animations**: Smooth transitions and loading states

### Components
- **App Shell**: Responsive sidebar navigation with header
- **Form Components**: Validated inputs with helpful hints
- **Data Tables**: Sortable, responsive tables for planetary data
- **Cards**: Information cards with consistent styling
- **Notifications**: Toast-style notifications for user feedback

### Pages
1. **Home**: Welcome page with features overview and quick actions
2. **Chart**: Birth chart generation with detailed planetary information
3. **Compatibility**: Relationship analysis using traditional methods
4. **About**: Project information and technology details

## 🔧 Configuration

### Environment Setup
The UI connects to the AstroGuide API server. Ensure the backend is running:

```bash
# In the main astroguide directory
poetry run uvicorn astroguide.web:app --host 0.0.0.0 --port 8000
```

### API Configuration
API settings are configured in `src/services/api.js`:
- Base URL: `http://localhost:8000`
- Timeout: 30 seconds
- Automatic error handling and retry logic

### Theme Configuration
Themes are configured in `tailwind.config.js` using Skeleton UI presets:
- Primary theme: Wintry (cool blues and purples)
- Secondary theme: Modern (contemporary neutrals)
- Custom color palette for astrology-specific elements

## 📱 Features Detail

### Birth Chart Generation
- **Interactive Form**: Step-by-step birth data collection
- **Smart Validation**: Real-time validation with helpful error messages
- **Location Services**: GPS integration for current location
- **Sample Data**: Quick-fill buttons for testing
- **Comprehensive Results**: Planetary positions, houses, aspects, dashas, yogas

### Compatibility Analysis
- **Dual Forms**: Side-by-side birth data collection for two people
- **Guna Milan**: Traditional 8-point compatibility analysis
- **Visual Score**: Progress bars and color-coded compatibility levels
- **Detailed Breakdown**: Individual category scores with explanations
- **Chart Comparison**: Side-by-side natal chart summaries

### User Experience
- **Loading States**: Smooth loading indicators during calculations
- **Error Handling**: Graceful error messages with recovery suggestions
- **Responsive Navigation**: Collapsible sidebar for mobile devices
- **Keyboard Navigation**: Full keyboard accessibility support
- **Touch Friendly**: Optimized for touch devices and mobile browsers

## 🧩 API Integration

### Service Layer
The `api.js` service provides a clean interface to the AstroGuide backend:

```javascript
import { astroAPI } from '@/services/api'

// Generate birth chart
const chart = await astroAPI.generateChart(birthData)

// Calculate compatibility
const compatibility = await astroAPI.calculateCompatibility(person1, person2)

// Get current planetary positions
const positions = await astroAPI.getCurrentPositions(lat, lon)
```

### Error Handling
- Automatic retry for network errors
- User-friendly error messages
- Connection status monitoring
- Graceful degradation when API is unavailable

## 🎯 Development

### Getting Started
1. Ensure AstroGuide API is running on port 8000
2. Install dependencies: `npm install`
3. Start development server: `npm run dev`
4. Open http://localhost:5173 in your browser

### Development Features
- **Hot Module Replacement**: Instant updates during development
- **TypeScript Support**: Optional TypeScript usage
- **ESLint Integration**: Code quality and consistency
- **Component DevTools**: Vue DevTools support for debugging

### Building for Production
```bash
# Build optimized production bundle
npm run build

# Preview production build locally
npm run preview

# Lint code
npm run lint
```

## 🌟 Modern Features

### Performance
- **Lazy Loading**: Route-based code splitting
- **Tree Shaking**: Unused code elimination
- **Asset Optimization**: Automatic image and CSS optimization
- **Caching**: Efficient browser caching strategies

### Accessibility
- **WCAG Compliance**: Follows accessibility guidelines
- **Screen Reader Support**: Semantic HTML and ARIA labels
- **Keyboard Navigation**: Full keyboard support
- **Focus Management**: Proper focus handling

### Progressive Web App
- **Responsive Design**: Works on all device sizes
- **Fast Loading**: Optimized assets and lazy loading
- **Offline Capability**: Service worker ready (optional)

## 📖 Documentation

### Component Documentation
Each component includes:
- Props and events documentation
- Usage examples
- Accessibility notes
- Styling guidelines

### API Documentation
- Complete endpoint documentation
- Request/response examples
- Error handling patterns
- Authentication setup (future)

## 🤝 Contributing

### Code Style
- Vue 3 Composition API
- ESLint configuration included
- Prettier for code formatting
- Consistent naming conventions

### Development Workflow
1. Create feature branch
2. Implement changes with tests
3. Run linting and build checks
4. Submit pull request
5. Code review and merge

## 📄 License

MIT License - see main project LICENSE file for details.

## 🙏 Acknowledgments

- **Vue.js Team**: For the excellent framework and ecosystem
- **Tailwind CSS**: For the utility-first CSS framework
- **Skeleton Labs**: For the beautiful UI component library
- **Vite Team**: For the lightning-fast build tool
- **AstroGuide Project**: For the comprehensive astrology backend

---

*Built with ❤️ using modern web technologies and traditional Vedic wisdom*