<template>
  <div class="space-y-8">
    <!-- Header -->
    <div class="text-center">
      <h1 class="text-4xl font-bold bg-gradient-to-r from-primary-600 to-secondary-600 bg-clip-text text-transparent mb-4">
        About AstralMath
      </h1>
      <p class="text-xl text-surface-600-300-token max-w-3xl mx-auto">
        A comprehensive Vedic astrology toolkit that combines ancient wisdom with modern precision
      </p>
    </div>

    <!-- Features Overview -->
    <div class="grid grid-cols-1 lg:grid-cols-2 gap-8">
      <div class="card p-8 bg-surface-100-800-token">
        <h2 class="text-2xl font-bold mb-6 text-primary-600-300-token">Core Features</h2>
        <div class="space-y-4">
          <div class="flex items-start space-x-3">
            <div class="text-2xl">⭐</div>
            <div>
              <h3 class="font-bold">Birth Chart Generation</h3>
              <p class="text-sm text-surface-600-300-token">
                Detailed Vedic birth charts with planetary positions, houses, and nakshatras
              </p>
            </div>
          </div>
          <div class="flex items-start space-x-3">
            <div class="text-2xl">💕</div>
            <div>
              <h3 class="font-bold">Compatibility Analysis</h3>
              <p class="text-sm text-surface-600-300-token">
                Traditional Guna Milan for relationship compatibility assessment
              </p>
            </div>
          </div>
          <div class="flex items-start space-x-3">
            <div class="text-2xl">🔮</div>
            <div>
              <h3 class="font-bold">Dasha Predictions</h3>
              <p class="text-sm text-surface-600-300-token">
                Vimshottari dasha system for timing of life events
              </p>
            </div>
          </div>
          <div class="flex items-start space-x-3">
            <div class="text-2xl">🧠</div>
            <div>
              <h3 class="font-bold">AI Interpretations</h3>
              <p class="text-sm text-surface-600-300-token">
                Personalized insights powered by advanced AI technology
              </p>
            </div>
          </div>
        </div>
      </div>

      <div class="card p-8 bg-surface-100-800-token">
        <h2 class="text-2xl font-bold mb-6 text-secondary-600-300-token">Technical Excellence</h2>
        <div class="space-y-4">
          <div class="flex items-start space-x-3">
            <div class="text-2xl">🎯</div>
            <div>
              <h3 class="font-bold">Swiss Ephemeris</h3>
              <p class="text-sm text-surface-600-300-token">
                Arc-second precision astronomical calculations
              </p>
            </div>
          </div>
          <div class="flex items-start space-x-3">
            <div class="text-2xl">🔧</div>
            <div>
              <h3 class="font-bold">Modern Architecture</h3>
              <p class="text-sm text-surface-600-300-token">
                Vue 3, Tailwind CSS, and responsive design
              </p>
            </div>
          </div>
          <div class="flex items-start space-x-3">
            <div class="text-2xl">🌐</div>
            <div>
              <h3 class="font-bold">REST API</h3>
              <p class="text-sm text-surface-600-300-token">
                FastAPI backend with automatic documentation
              </p>
            </div>
          </div>
          <div class="flex items-start space-x-3">
            <div class="text-2xl">📱</div>
            <div>
              <h3 class="font-bold">Responsive Design</h3>
              <p class="text-sm text-surface-600-300-token">
                Works seamlessly on desktop and mobile devices
              </p>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Technology Stack -->
    <div class="card p-8 bg-gradient-to-r from-primary-50 to-secondary-50 dark:from-surface-800 dark:to-surface-700">
      <h2 class="text-2xl font-bold mb-6 text-center text-primary-600-300-token">Technology Stack</h2>
      <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
        <div class="text-center">
          <h3 class="font-bold text-lg mb-3">Frontend</h3>
          <div class="space-y-2 text-sm">
            <div>Vue 3 with Composition API</div>
            <div>Tailwind CSS</div>
            <div>Skeleton UI Components</div>
            <div>Vite Build Tool</div>
          </div>
        </div>
        <div class="text-center">
          <h3 class="font-bold text-lg mb-3">Backend</h3>
          <div class="space-y-2 text-sm">
            <div>Python 3.11+</div>
            <div>FastAPI Framework</div>
            <div>Swiss Ephemeris</div>
            <div>OpenAI Integration</div>
          </div>
        </div>
        <div class="text-center">
          <h3 class="font-bold text-lg mb-3">Infrastructure</h3>
          <div class="space-y-2 text-sm">
            <div>RESTful API Design</div>
            <div>Automatic Documentation</div>
            <div>Cross-platform Support</div>
            <div>Modern Web Standards</div>
          </div>
        </div>
      </div>
    </div>

    <!-- Vedic Astrology Principles -->
    <div class="card p-8 bg-surface-100-800-token">
      <h2 class="text-2xl font-bold mb-6 text-primary-600-300-token">Vedic Astrology Principles</h2>
      <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div>
          <h3 class="font-bold text-lg mb-3 text-secondary-600-300-token">Sidereal System</h3>
          <p class="text-surface-600-300-token mb-4">
            AstralMath uses the sidereal zodiac system, which accounts for the precession of equinoxes
            using the Lahiri ayanamsa, providing more accurate astronomical positions.
          </p>
          <h3 class="font-bold text-lg mb-3 text-secondary-600-300-token">Traditional Methods</h3>
          <p class="text-surface-600-300-token">
            All calculations follow authentic Vedic principles from classical texts like
            Brihat Parashara Hora Shastra and Jaimini Sutras.
          </p>
        </div>
        <div>
          <h3 class="font-bold text-lg mb-3 text-secondary-600-300-token">Key Components</h3>
          <ul class="space-y-2 text-surface-600-300-token">
            <li>• 27 Nakshatras with pada divisions</li>
            <li>• 12 Houses using Placidus system</li>
            <li>• 9 Planets including lunar nodes</li>
            <li>• Vimshottari dasha system</li>
            <li>• Yoga combinations</li>
            <li>• Shadbala planetary strength</li>
            <li>• Ashtakavarga benefic points</li>
            <li>• Guna Milan compatibility</li>
          </ul>
        </div>
      </div>
    </div>

    <!-- Development Team -->
    <div class="card p-8 bg-surface-100-800-token">
      <h2 class="text-2xl font-bold mb-6 text-center text-primary-600-300-token">Development</h2>
      <div class="text-center max-w-2xl mx-auto">
        <p class="text-surface-600-300-token mb-6">
          AstralMath is an open-source project that aims to make authentic Vedic astrology
          accessible through modern technology. The project combines traditional astrological
          knowledge with contemporary software engineering practices.
        </p>
        <div class="flex justify-center space-x-4">
          <a
            href="https://github.com/yourusername/astralmath"
            target="_blank"
            class="btn variant-outline-primary"
          >
            <svg class="w-5 h-5 mr-2" fill="currentColor" viewBox="0 0 20 20">
              <path fill-rule="evenodd" d="M10 0C4.477 0 0 4.484 0 10.017c0 4.425 2.865 8.18 6.839 9.504.5.092.682-.217.682-.483 0-.237-.008-.868-.013-1.703-2.782.605-3.369-1.343-3.369-1.343-.454-1.158-1.11-1.466-1.11-1.466-.908-.62.069-.608.069-.608 1.003.07 1.531 1.032 1.531 1.032.892 1.53 2.341 1.088 2.91.832.092-.647.35-1.088.636-1.338-2.22-.253-4.555-1.113-4.555-4.951 0-1.093.39-1.988 1.029-2.688-.103-.253-.446-1.272.098-2.65 0 0 .84-.27 2.75 1.026A9.564 9.564 0 0110 4.844c.85.004 1.705.115 2.504.337 1.909-1.296 2.747-1.027 2.747-1.027.546 1.379.203 2.398.1 2.651.64.7 1.028 1.595 1.028 2.688 0 3.848-2.339 4.695-4.566 4.942.359.31.678.921.678 1.856 0 1.338-.012 2.419-.012 2.747 0 .268.18.58.688.482A10.019 10.019 0 0020 10.017C20 4.484 15.522 0 10 0z" clip-rule="evenodd" />
            </svg>
            View on GitHub
          </a>
          <a
            href="http://localhost:8000/docs"
            target="_blank"
            class="btn variant-outline-secondary"
          >
            API Documentation
          </a>
        </div>
      </div>
    </div>

    <!-- Version Information -->
    <div class="card p-6 bg-surface-100-800-token">
      <div class="text-center">
        <h3 class="font-bold text-lg mb-2">Version Information</h3>
        <div class="grid grid-cols-1 md:grid-cols-3 gap-4 text-sm">
          <div>
            <span class="text-surface-600-300-token">UI Version:</span>
            <span class="font-mono ml-2">1.0.0</span>
          </div>
          <div>
            <span class="text-surface-600-300-token">API Version:</span>
            <span class="font-mono ml-2">0.1.0</span>
          </div>
          <div>
            <span class="text-surface-600-300-token">Swiss Ephemeris:</span>
            <span class="font-mono ml-2">2.10.3.2</span>
          </div>
        </div>
      </div>
    </div>

    <!-- Acknowledgments -->
    <div class="card p-8 bg-gradient-to-r from-primary-50 to-secondary-50 dark:from-surface-800 dark:to-surface-700">
      <h2 class="text-2xl font-bold mb-6 text-center text-primary-600-300-token">Acknowledgments</h2>
      <div class="text-center max-w-4xl mx-auto">
        <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
          <div>
            <h3 class="font-bold mb-2">Technical Foundations</h3>
            <ul class="text-sm text-surface-600-300-token space-y-1">
              <li>Swiss Ephemeris for astronomical calculations</li>
              <li>OpenAI for AI-powered interpretations</li>
              <li>Vue.js ecosystem and community</li>
              <li>Tailwind CSS framework</li>
              <li>Skeleton UI component library</li>
            </ul>
          </div>
          <div>
            <h3 class="font-bold mb-2">Astrological Sources</h3>
            <ul class="text-sm text-surface-600-300-token space-y-1">
              <li>Brihat Parashara Hora Shastra</li>
              <li>Jaimini Sutras</li>
              <li>Phaladeepika</li>
              <li>Saravali</li>
              <li>Traditional Vedic astrology lineages</li>
            </ul>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
// No reactive state needed for this static page
</script>