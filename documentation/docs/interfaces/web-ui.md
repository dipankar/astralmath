# Web UI

AstroGuide includes a modern web interface built with Vue 3 and Tailwind CSS for interactive chart generation and analysis.

## Quick Start

### Prerequisites

- Node.js 16 or higher
- Running backend API (port 8000)

### Start the UI

```bash
# Start both backend and frontend
make dev

# Or start frontend only (backend must be running)
cd astroguide-ui
npm install
npm run dev
```

### Access

Open your browser to: **http://localhost:5173**

## Features

### Birth Chart Generator

1. Enter birth details:
   - Date and time
   - Location (latitude/longitude)
   - Timezone

2. View results:
   - Visual chart representation
   - Planetary positions table
   - House placements
   - Nakshatra information

### Compatibility Calculator

1. Enter details for both people
2. Get Guna Milan scores
3. View detailed kuta breakdown
4. See compatibility recommendation

### Interactive Charts

- Hover over planets for details
- Click houses for interpretations
- Toggle between chart styles

## Screenshots

### Home Page

The landing page with quick access to all features.

### Chart View

Displays:
- North Indian style chart
- Planet positions sidebar
- Dasha timeline
- Yoga list

### Compatibility View

Shows:
- Total score out of 36
- Individual kuta scores
- Graphical representation
- Recommendations

## Configuration

### API Endpoint

The frontend connects to the backend API. Configure in `astroguide-ui/src/services/api.js`:

```javascript
const API_BASE = 'http://localhost:8000';
```

### Styling

Customize appearance in `astroguide-ui/tailwind.config.js`:

```javascript
module.exports = {
  theme: {
    extend: {
      colors: {
        primary: '#7c3aed',  // Purple
        secondary: '#f59e0b' // Amber
      }
    }
  }
}
```

## Development

### Project Structure

```
astroguide-ui/
├── src/
│   ├── views/           # Page components
│   │   ├── Home.vue
│   │   ├── Chart.vue
│   │   ├── Compatibility.vue
│   │   └── About.vue
│   ├── components/      # Reusable components
│   │   ├── PersonForm.vue
│   │   └── ChartDisplay.vue
│   ├── services/        # API client
│   │   └── api.js
│   ├── composables/     # Vue composables
│   │   └── useNotifications.js
│   ├── App.vue
│   └── main.js
├── public/
├── package.json
└── tailwind.config.js
```

### Running Development Server

```bash
cd astroguide-ui
npm run dev
```

The dev server supports hot module replacement for instant updates.

### Building for Production

```bash
cd astroguide-ui
npm run build
npm run preview  # Preview the production build
```

Build output is in `astroguide-ui/dist/`.

## Components

### PersonForm

Reusable form for birth details:

```vue
<PersonForm
  v-model="personData"
  title="Person 1"
  @submit="calculateChart"
/>
```

### ChartDisplay

Display chart visualization:

```vue
<ChartDisplay
  :chart="chartData"
  :style="'north-indian'"
/>
```

## API Integration

The `api.js` service handles all backend communication:

```javascript
import api from '@/services/api';

// Generate chart
const chart = await api.generateChart({
  year: 1990, month: 5, day: 15,
  hour: 14, minute: 30,
  latitude: 28.6139, longitude: 77.2090,
  timezone: 'Asia/Kolkata'
});

// Calculate compatibility
const result = await api.calculateCompatibility(person1, person2);
```

### Error Handling

The API service includes error handling:

```javascript
try {
  const chart = await api.generateChart(data);
} catch (error) {
  // Handle error
  console.error('API Error:', error.message);
}
```

## Notifications

Use the notifications composable:

```javascript
import { useNotifications } from '@/composables/useNotifications';

const { success, error, warning } = useNotifications();

success('Chart generated successfully!');
error('Failed to generate chart');
```

## Responsive Design

The UI is fully responsive:
- **Desktop**: Full layout with sidebars
- **Tablet**: Adjusted layout
- **Mobile**: Stacked layout with collapsible sections

## Browser Support

- Chrome 80+
- Firefox 75+
- Safari 13+
- Edge 80+

## Troubleshooting

### API Connection Issues

1. Verify backend is running on port 8000
2. Check CORS configuration
3. Verify network connectivity

```bash
# Test API
curl http://localhost:8000/health
```

### Build Errors

```bash
# Clear cache and reinstall
rm -rf node_modules
npm install
npm run dev
```

### Style Issues

```bash
# Rebuild Tailwind
npm run build
```

## Next Steps

- [Web API](web-api.md) - API documentation
- [Python Library](python-library.md) - Backend integration
- [CLI Commands](cli.md) - Command-line usage
