# AstroGuide UI

A SvelteKit-based web interface for the AstroGuide Vedic astrology toolkit.

## Features

- Generate Vedic birth charts with planetary positions
- Calculate Vimshottari dasha periods
- Analyze compatibility between two individuals
- Responsive design that works on desktop and mobile devices

## Prerequisites

- Node.js (v16 or higher)
- npm (v7 or higher)

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd astroguide-ui
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

## Development

To start the development server:

```bash
npm run dev
```

The application will be available at http://localhost:5173

## Building for Production

To create a production build:

```bash
npm run build
```

To preview the production build:

```bash
npm run preview
```

## Project Structure

```
src/
├── lib/          # Shared utilities and components
├── routes/       # Page components and routes
├── app.html      # HTML template
└── app.css       # Global styles
```

## API Integration

The UI communicates with the AstroGuide web service API running on http://localhost:8000.
Make sure the backend service is running before using the UI.

## Pages

1. **Home** - Overview of AstroGuide features
2. **Chart** - Generate and view birth charts
3. **Compatibility** - Calculate compatibility between two individuals

## Technologies Used

- [SvelteKit](https://kit.svelte.dev/) - Web framework
- [Svelte](https://svelte.dev/) - Component framework
- [Vite](https://vitejs.dev/) - Build tool