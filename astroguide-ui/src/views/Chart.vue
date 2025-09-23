<template>
  <div class="space-y-6">
    <!-- Page Header -->
    <div class="flex flex-col lg:flex-row lg:items-center lg:justify-between">
      <div>
        <h1 class="text-3xl font-bold text-primary-600-300-token">Birth Chart Generator</h1>
        <p class="text-surface-600-300-token mt-1">
          Generate detailed Vedic birth charts with planetary positions and interpretations
        </p>
      </div>
      <div v-if="chartData" class="mt-4 lg:mt-0">
        <button
          @click="clearChart"
          class="btn variant-ghost-error"
        >
          Clear Chart
        </button>
      </div>
    </div>

    <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
      <!-- Birth Data Form -->
      <div class="lg:col-span-1">
        <div class="card p-6 bg-surface-100-800-token">
          <h2 class="text-xl font-bold mb-4 text-primary-600-300-token">Birth Information</h2>

          <form @submit.prevent="generateChart" class="space-y-4">
            <!-- Date Fields -->
            <div class="grid grid-cols-3 gap-3">
              <div>
                <label class="label">
                  <span>Year</span>
                  <input
                    v-model.number="birthData.year"
                    type="number"
                    min="1900"
                    max="2100"
                    required
                    class="input"
                    placeholder="1990"
                  />
                </label>
              </div>
              <div>
                <label class="label">
                  <span>Month</span>
                  <input
                    v-model.number="birthData.month"
                    type="number"
                    min="1"
                    max="12"
                    required
                    class="input"
                    placeholder="5"
                  />
                </label>
              </div>
              <div>
                <label class="label">
                  <span>Day</span>
                  <input
                    v-model.number="birthData.day"
                    type="number"
                    min="1"
                    max="31"
                    required
                    class="input"
                    placeholder="15"
                  />
                </label>
              </div>
            </div>

            <!-- Time Fields -->
            <div class="grid grid-cols-2 gap-3">
              <div>
                <label class="label">
                  <span>Hour (24h)</span>
                  <input
                    v-model.number="birthData.hour"
                    type="number"
                    min="0"
                    max="23"
                    required
                    class="input"
                    placeholder="14"
                  />
                </label>
              </div>
              <div>
                <label class="label">
                  <span>Minute</span>
                  <input
                    v-model.number="birthData.minute"
                    type="number"
                    min="0"
                    max="59"
                    required
                    class="input"
                    placeholder="30"
                  />
                </label>
              </div>
            </div>

            <!-- Location Fields -->
            <div>
              <label class="label">
                <span>Latitude</span>
                <input
                  v-model.number="birthData.latitude"
                  type="number"
                  step="0.0001"
                  min="-90"
                  max="90"
                  required
                  class="input"
                  placeholder="28.6139"
                />
              </label>
            </div>

            <div>
              <label class="label">
                <span>Longitude</span>
                <input
                  v-model.number="birthData.longitude"
                  type="number"
                  step="0.0001"
                  min="-180"
                  max="180"
                  required
                  class="input"
                  placeholder="77.2090"
                />
              </label>
            </div>

            <!-- Timezone -->
            <div>
              <label class="label">
                <span>Timezone</span>
                <select v-model="birthData.timezone" required class="select">
                  <option value="">Select timezone...</option>
                  <option v-for="tz in commonTimezones" :key="tz.value" :value="tz.value">
                    {{ tz.label }}
                  </option>
                </select>
              </label>
            </div>

            <!-- Submit Button -->
            <button
              type="submit"
              :disabled="loading"
              class="btn variant-filled-primary w-full"
            >
              {{ loading ? 'Generating Chart...' : 'Generate Chart' }}
            </button>

            <!-- Quick Fill Buttons -->
            <div class="space-y-2">
              <p class="text-sm text-surface-600-300-token">Quick fill:</p>
              <div class="flex flex-wrap gap-2">
                <button
                  type="button"
                  @click="fillSampleData"
                  class="btn btn-sm variant-ghost-secondary"
                >
                  Sample Data
                </button>
                <button
                  type="button"
                  @click="useCurrentLocation"
                  class="btn btn-sm variant-ghost-tertiary"
                >
                  Current Location
                </button>
              </div>
            </div>
          </form>
        </div>
      </div>

      <!-- Chart Results -->
      <div class="lg:col-span-2">
        <div v-if="loading" class="card p-6 bg-surface-100-800-token">
          <div class="flex items-center justify-center h-64">
            <div class="text-center">
              <div class="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-500 mx-auto mb-4"></div>
              <p class="text-lg text-surface-600-300-token">Generating your birth chart...</p>
            </div>
          </div>
        </div>

        <div v-else-if="chartData" class="space-y-6">
          <!-- Chart Overview -->
          <div class="card p-6 bg-surface-100-800-token">
            <h2 class="text-xl font-bold mb-4 text-primary-600-300-token">Chart Overview</h2>
            <div class="grid grid-cols-2 lg:grid-cols-4 gap-4">
              <div class="text-center">
                <div class="text-2xl font-bold text-primary-500">{{ formatDegree(chartData.ascendant) }}</div>
                <div class="text-sm text-surface-600-300-token">Ascendant</div>
              </div>
              <div class="text-center">
                <div class="text-2xl font-bold text-secondary-500">{{ getSignName(chartData.planets?.SU?.sign) }}</div>
                <div class="text-sm text-surface-600-300-token">Sun Sign</div>
              </div>
              <div class="text-center">
                <div class="text-2xl font-bold text-tertiary-500">{{ getSignName(chartData.planets?.MO?.sign) }}</div>
                <div class="text-sm text-surface-600-300-token">Moon Sign</div>
              </div>
              <div class="text-center">
                <div class="text-2xl font-bold text-warning-500">{{ chartData.planets?.MO?.nakshatra || 'N/A' }}</div>
                <div class="text-sm text-surface-600-300-token">Moon Nakshatra</div>
              </div>
            </div>
          </div>

          <!-- Planetary Positions -->
          <div class="card p-6 bg-surface-100-800-token">
            <h2 class="text-xl font-bold mb-4 text-primary-600-300-token">Planetary Positions</h2>
            <div class="overflow-x-auto">
              <table class="table table-hover w-full">
                <thead>
                  <tr class="bg-surface-200-700-token">
                    <th>Planet</th>
                    <th>Sign</th>
                    <th>House</th>
                    <th>Longitude</th>
                    <th>Nakshatra</th>
                  </tr>
                </thead>
                <tbody>
                  <tr v-for="(planet, code) in chartData.planets" :key="code">
                    <td class="font-medium">{{ getPlanetName(code) }}</td>
                    <td>{{ getSignName(planet.sign) }}</td>
                    <td>{{ planet.house }}</td>
                    <td>{{ formatDegree(planet.longitude) }}</td>
                    <td>{{ planet.nakshatra || 'N/A' }}</td>
                  </tr>
                </tbody>
              </table>
            </div>
          </div>

          <!-- Houses -->
          <div class="card p-6 bg-surface-100-800-token">
            <h2 class="text-xl font-bold mb-4 text-primary-600-300-token">House Cusps</h2>
            <div class="grid grid-cols-2 lg:grid-cols-4 gap-4">
              <div
                v-for="(house, index) in chartData.houses"
                :key="index"
                class="p-3 bg-surface-50-900-token rounded-lg"
              >
                <div class="font-bold text-primary-500">House {{ index + 1 }}</div>
                <div class="text-sm text-surface-600-300-token">
                  {{ getSignName(house.sign) }} - {{ formatDegree(house.longitude) }}
                </div>
              </div>
            </div>
          </div>

          <!-- Dashas -->
          <div v-if="chartData.dashas" class="card p-6 bg-surface-100-800-token">
            <h2 class="text-xl font-bold mb-4 text-primary-600-300-token">Dasha Periods</h2>
            <div class="space-y-2">
              <div
                v-for="(dasha, index) in chartData.dashas.slice(0, 5)"
                :key="index"
                class="flex justify-between items-center p-3 bg-surface-50-900-token rounded-lg"
              >
                <div>
                  <span class="font-medium">{{ getPlanetName(dasha.planet) }}</span>
                  <span class="text-sm text-surface-600-300-token ml-2">Dasha</span>
                </div>
                <div class="text-sm text-surface-600-300-token">
                  {{ formatDate(dasha.start_date) }} - {{ formatDate(dasha.end_date) }}
                </div>
              </div>
            </div>
          </div>

          <!-- Yogas -->
          <div v-if="chartData.yogas?.length" class="card p-6 bg-surface-100-800-token">
            <h2 class="text-xl font-bold mb-4 text-primary-600-300-token">Detected Yogas</h2>
            <div class="space-y-3">
              <div
                v-for="(yoga, index) in chartData.yogas"
                :key="index"
                class="p-4 bg-surface-50-900-token rounded-lg border-l-4 border-primary-500"
              >
                <h3 class="font-bold text-primary-600-300-token">{{ yoga.name }}</h3>
                <p class="text-sm text-surface-600-300-token mt-1">{{ yoga.description }}</p>
              </div>
            </div>
          </div>
        </div>

        <!-- Empty State -->
        <div v-else class="card p-6 bg-surface-100-800-token">
          <div class="text-center py-12">
            <div class="text-6xl mb-4">⭐</div>
            <h2 class="text-2xl font-bold text-surface-600-300-token mb-2">Generate Your Birth Chart</h2>
            <p class="text-surface-600-300-token">
              Fill in your birth details on the left to generate a detailed Vedic birth chart
            </p>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { astroAPI } from '@/services/api'
import { useNotifications } from '@/composables/useNotifications'

const route = useRoute()
const { success, error } = useNotifications()

// Reactive state
const loading = ref(false)
const chartData = ref(null)

// Birth data form
const birthData = ref({
  year: null,
  month: null,
  day: null,
  hour: null,
  minute: null,
  latitude: null,
  longitude: null,
  timezone: ''
})

// Common timezones
const commonTimezones = [
  { value: 'Asia/Kolkata', label: 'Asia/Kolkata (IST)' },
  { value: 'America/New_York', label: 'America/New_York (EST)' },
  { value: 'America/Los_Angeles', label: 'America/Los_Angeles (PST)' },
  { value: 'Europe/London', label: 'Europe/London (GMT)' },
  { value: 'Europe/Berlin', label: 'Europe/Berlin (CET)' },
  { value: 'Asia/Tokyo', label: 'Asia/Tokyo (JST)' },
  { value: 'Australia/Sydney', label: 'Australia/Sydney (AEST)' }
]

// Planet names mapping
const planetNames = {
  SU: 'Sun',
  MO: 'Moon',
  MA: 'Mars',
  ME: 'Mercury',
  JU: 'Jupiter',
  VE: 'Venus',
  SA: 'Saturn',
  RA: 'Rahu',
  KE: 'Ketu'
}

// Sign names
const signNames = [
  'Aries', 'Taurus', 'Gemini', 'Cancer', 'Leo', 'Virgo',
  'Libra', 'Scorpio', 'Sagittarius', 'Capricorn', 'Aquarius', 'Pisces'
]

// Methods
const generateChart = async () => {
  if (!validateForm()) return

  loading.value = true
  try {
    const result = await astroAPI.generateChart(birthData.value)
    chartData.value = result
    success('Birth chart generated successfully!')
  } catch (err) {
    error(`Failed to generate chart: ${err.message}`)
  } finally {
    loading.value = false
  }
}

const validateForm = () => {
  const data = birthData.value
  if (!data.year || !data.month || !data.day || data.hour === null || data.minute === null) {
    error('Please fill in all date and time fields')
    return false
  }
  if (!data.latitude || !data.longitude) {
    error('Please provide latitude and longitude')
    return false
  }
  if (!data.timezone) {
    error('Please select a timezone')
    return false
  }
  return true
}

const fillSampleData = () => {
  birthData.value = {
    year: 1990,
    month: 5,
    day: 15,
    hour: 14,
    minute: 30,
    latitude: 28.6139,
    longitude: 77.2090,
    timezone: 'Asia/Kolkata'
  }
}

const useCurrentLocation = () => {
  if ('geolocation' in navigator) {
    navigator.geolocation.getCurrentPosition(
      (position) => {
        birthData.value.latitude = position.coords.latitude
        birthData.value.longitude = position.coords.longitude
        success('Location updated from GPS')
      },
      (err) => {
        error('Failed to get current location')
      }
    )
  } else {
    error('Geolocation is not supported by this browser')
  }
}

const clearChart = () => {
  chartData.value = null
  success('Chart cleared')
}

// Utility functions
const getPlanetName = (code) => planetNames[code] || code
const getSignName = (signNumber) => signNames[signNumber - 1] || `Sign ${signNumber}`

const formatDegree = (longitude) => {
  if (typeof longitude !== 'number') return 'N/A'
  const degrees = Math.floor(longitude)
  const minutes = Math.floor((longitude - degrees) * 60)
  return `${degrees}°${minutes}'`
}

const formatDate = (dateString) => {
  if (!dateString) return 'N/A'
  try {
    return new Date(dateString).toLocaleDateString()
  } catch {
    return dateString
  }
}

// Initialize
onMounted(() => {
  // Check for sample query parameter
  if (route.query.sample === 'true') {
    fillSampleData()
  }
})
</script>