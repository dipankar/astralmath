<template>
  <div class="space-y-8">
    <!-- Hero Section -->
    <div class="text-center py-12">
      <div class="max-w-4xl mx-auto">
        <h1 class="text-4xl md:text-6xl font-bold bg-gradient-to-r from-primary-600 to-secondary-600 bg-clip-text text-transparent mb-6">
          Welcome to AstroGuide
        </h1>
        <p class="text-xl text-surface-600-300-token mb-8">
          Professional Vedic astrology calculations with modern precision and traditional wisdom
        </p>
        <div class="flex flex-col sm:flex-row gap-4 justify-center">
          <router-link
            to="/chart"
            class="btn variant-filled-primary text-lg px-8 py-3"
          >
            Generate Birth Chart
          </router-link>
          <router-link
            to="/compatibility"
            class="btn variant-outline-secondary text-lg px-8 py-3"
          >
            Check Compatibility
          </router-link>
        </div>
      </div>
    </div>

    <!-- Current Planetary Positions (always visible, auto-refreshing) -->
    <div class="card p-6 bg-surface-100-800-token">
      <div class="flex items-center justify-between mb-4">
        <h2 class="text-2xl font-bold text-primary-600-300-token">Current Planetary Positions</h2>
        <div class="flex items-center gap-2">
          <span v-if="currentPositions" class="text-xs text-surface-500">
            Updates every 60s
          </span>
          <button
            @click="loadDefaultPositions"
            :disabled="positionsLoading"
            class="btn btn-sm variant-ghost-primary"
          >
            {{ positionsLoading ? 'Updating...' : 'Refresh' }}
          </button>
        </div>
      </div>

      <div v-if="positionsLoading && !currentPositions" class="flex items-center justify-center h-32">
        <div class="animate-spin rounded-full h-8 w-8 border-b-2 border-primary-500"></div>
      </div>

      <div v-else-if="currentPositions">
        <p class="text-sm text-surface-500 mb-4">
          As of {{ formatDateTime(currentPositions.date) }} (Sidereal/Lahiri Ayanamsa)
        </p>
        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          <div
            v-for="(pos, code) in currentPositions.positions"
            :key="code"
            class="p-4 bg-surface-50-900-token rounded-lg"
          >
            <div class="flex items-center justify-between">
              <div>
                <h3 class="text-lg font-bold text-primary-500">{{ pos.name }}</h3>
                <div class="text-surface-600-300-token">{{ pos.sign }}</div>
              </div>
              <div class="text-right">
                <div class="text-lg font-mono">{{ pos.degree.toFixed(2) }}&#176;</div>
                <div class="text-sm text-surface-500">{{ pos.nakshatra }}</div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <div v-else class="text-center text-surface-500 py-8">
        <p>Unable to load planetary positions</p>
        <button @click="loadDefaultPositions" class="btn btn-sm variant-ghost-primary mt-2">
          Try Again
        </button>
      </div>
    </div>

    <!-- Features Grid -->
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
      <div
        v-for="feature in features"
        :key="feature.title"
        class="card p-6 bg-surface-100-800-token hover:bg-surface-200-700-token transition-colors duration-300"
      >
        <div class="text-4xl mb-4">{{ feature.icon }}</div>
        <h3 class="text-xl font-bold mb-3 text-primary-600-300-token">{{ feature.title }}</h3>
        <p class="text-surface-600-300-token">{{ feature.description }}</p>
      </div>
    </div>

    <!-- API Status -->
    <div class="card p-6 bg-surface-100-800-token">
      <h2 class="text-2xl font-bold mb-4 text-primary-600-300-token">System Status</h2>
      <div class="flex items-center space-x-4">
        <div class="flex items-center space-x-2">
          <div
            class="w-3 h-3 rounded-full"
            :class="apiStatus === 'connected' ? 'bg-success-500' : 'bg-error-500'"
          ></div>
          <span class="font-medium">
            API Server: {{ apiStatus === 'connected' ? 'Connected' : 'Disconnected' }}
          </span>
        </div>
        <button
          @click="checkApiStatus"
          :disabled="checking"
          class="btn btn-sm variant-ghost-primary"
        >
          {{ checking ? 'Checking...' : 'Refresh' }}
        </button>
      </div>
      <p v-if="apiStatus === 'disconnected'" class="text-error-500 mt-2 text-sm">
        Please ensure the AstroGuide API server is running on http://localhost:8001
      </p>
    </div>

    <!-- Quick Actions -->
    <div class="card p-6 bg-surface-100-800-token">
      <h3 class="text-xl font-bold mb-4 text-primary-600-300-token">Try a Sample Chart</h3>
      <p class="text-surface-600-300-token mb-4">
        Generate a sample birth chart to explore AstroGuide's features including Ashtakavarga, Shadbala, Jaimini analysis, and more.
      </p>
      <button
        @click="generateSampleChart"
        :disabled="loading"
        class="btn variant-filled-secondary"
      >
        {{ loading ? 'Generating...' : 'Generate Sample Chart' }}
      </button>
    </div>

    <!-- About Section -->
    <div class="card p-8 bg-gradient-to-r from-primary-50 to-secondary-50 dark:from-surface-800 dark:to-surface-700">
      <h2 class="text-3xl font-bold mb-6 text-center text-primary-600-300-token">
        Ancient Wisdom, Modern Technology
      </h2>
      <div class="max-w-4xl mx-auto text-center">
        <p class="text-lg text-surface-600-300-token mb-6">
          AstroGuide combines traditional Vedic astrology principles with cutting-edge astronomical calculations
          powered by the Swiss Ephemeris. Get accurate birth charts, compatibility analysis, and personalized
          insights with professional-grade precision.
        </p>
        <div class="grid grid-cols-1 md:grid-cols-3 gap-6 mt-8">
          <div class="text-center">
            <div class="text-3xl mb-2">&#127919;</div>
            <h4 class="font-bold text-primary-600-300-token">Precision</h4>
            <p class="text-sm text-surface-600-300-token">Arc-second accuracy</p>
          </div>
          <div class="text-center">
            <div class="text-3xl mb-2">&#128218;</div>
            <h4 class="font-bold text-primary-600-300-token">Traditional</h4>
            <p class="text-sm text-surface-600-300-token">Authentic Vedic methods</p>
          </div>
          <div class="text-center">
            <div class="text-3xl mb-2">&#128187;</div>
            <h4 class="font-bold text-primary-600-300-token">Modern</h4>
            <p class="text-sm text-surface-600-300-token">Contemporary interface</p>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from 'vue'
import { useRouter } from 'vue-router'
import { astroAPI } from '@/services/api'
import { useNotifications } from '@/composables/useNotifications'

const router = useRouter()
const { success, error } = useNotifications()

// Reactive state
const apiStatus = ref('checking')
const checking = ref(false)
const loading = ref(false)
const positionsLoading = ref(false)
const currentPositions = ref(null)

// Auto-refresh interval
let refreshInterval = null

// Features data
const features = [
  {
    icon: '\u2B50',
    title: 'Birth Charts',
    description: 'Generate detailed Vedic birth charts with planetary positions, houses, and nakshatras'
  },
  {
    icon: '\uD83D\uDD2E',
    title: 'Predictions',
    description: 'Analyze dashas, yogas, and planetary periods for timing and life events'
  },
  {
    icon: '\uD83D\uDC95',
    title: 'Compatibility',
    description: 'Calculate relationship compatibility using traditional Guna Milan methods'
  },
  {
    icon: '\uD83C\uDF1F',
    title: 'Real-time Data',
    description: 'Access current planetary positions and transit information'
  },
  {
    icon: '\uD83E\uDDE0',
    title: 'AI Insights',
    description: 'Get personalized interpretations powered by advanced AI technology'
  },
  {
    icon: '\uD83D\uDCCA',
    title: 'Advanced Analysis',
    description: 'Explore Shadbala, Ashtakavarga, and other sophisticated calculations'
  }
]

// Methods
const checkApiStatus = async () => {
  checking.value = true
  try {
    await astroAPI.healthCheck()
    apiStatus.value = 'connected'
    success('API server is connected and ready')
  } catch (err) {
    apiStatus.value = 'disconnected'
    error('Cannot connect to API server')
  } finally {
    checking.value = false
  }
}

const generateSampleChart = async () => {
  loading.value = true
  try {
    // Sample birth data (Delhi, India)
    const sampleData = {
      year: 1990,
      month: 5,
      day: 15,
      hour: 14,
      minute: 30,
      latitude: 28.6139,
      longitude: 77.2090,
      timezone: 'Asia/Kolkata'
    }

    await astroAPI.generateChart(sampleData)
    success('Sample chart generated successfully!')

    // Navigate to chart page with sample data
    router.push({
      path: '/chart',
      query: { sample: 'true' }
    })
  } catch (err) {
    error(`Failed to generate sample chart: ${err.message}`)
  } finally {
    loading.value = false
  }
}

const fetchPositions = async (latitude, longitude, showNotification = false) => {
  positionsLoading.value = true
  try {
    const positions = await astroAPI.getCurrentPositions(latitude, longitude)
    currentPositions.value = positions
    if (showNotification) {
      success('Planetary positions updated')
    }
  } catch (err) {
    if (showNotification) {
      error(`Failed to get current positions: ${err.message}`)
    }
  } finally {
    positionsLoading.value = false
  }
}

const loadDefaultPositions = () => {
  fetchPositions(28.6139, 77.2090, true)
}

const formatDateTime = (isoString) => {
  try {
    return new Date(isoString).toLocaleString()
  } catch {
    return isoString
  }
}

// Initialize
onMounted(() => {
  checkApiStatus()
  // Auto-load planetary positions (Delhi coordinates as default)
  fetchPositions(28.6139, 77.2090, false)
  // Set up 60-second auto-refresh interval
  refreshInterval = setInterval(() => {
    fetchPositions(28.6139, 77.2090, false)
  }, 60000)
})

// Cleanup on unmount
onUnmounted(() => {
  if (refreshInterval) {
    clearInterval(refreshInterval)
    refreshInterval = null
  }
})
</script>
