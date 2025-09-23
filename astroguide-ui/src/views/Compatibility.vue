<template>
  <div class="space-y-6">
    <!-- Page Header -->
    <div class="flex flex-col lg:flex-row lg:items-center lg:justify-between">
      <div>
        <h1 class="text-3xl font-bold text-primary-600-300-token">Compatibility Analysis</h1>
        <p class="text-surface-600-300-token mt-1">
          Analyze relationship compatibility using traditional Vedic Guna Milan methods
        </p>
      </div>
      <div v-if="compatibilityData" class="mt-4 lg:mt-0">
        <button
          @click="clearAnalysis"
          class="btn variant-ghost-error"
        >
          Clear Analysis
        </button>
      </div>
    </div>

    <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
      <!-- Input Forms -->
      <div class="lg:col-span-1 space-y-6">
        <!-- Person 1 Form -->
        <div class="card p-6 bg-surface-100-800-token">
          <h2 class="text-xl font-bold mb-4 text-primary-600-300-token">Person 1</h2>
          <PersonForm v-model="person1Data" :person-number="1" />
        </div>

        <!-- Person 2 Form -->
        <div class="card p-6 bg-surface-100-800-token">
          <h2 class="text-xl font-bold mb-4 text-secondary-600-300-token">Person 2</h2>
          <PersonForm v-model="person2Data" :person-number="2" />
        </div>

        <!-- Calculate Button -->
        <button
          @click="calculateCompatibility"
          :disabled="loading || !isFormValid"
          class="btn variant-filled-primary w-full"
        >
          {{ loading ? 'Calculating...' : 'Calculate Compatibility' }}
        </button>

        <!-- Quick Fill -->
        <div class="space-y-2">
          <p class="text-sm text-surface-600-300-token">Quick fill:</p>
          <div class="flex flex-wrap gap-2">
            <button
              type="button"
              @click="fillSampleData"
              class="btn btn-sm variant-ghost-secondary"
            >
              Sample Couple
            </button>
          </div>
        </div>
      </div>

      <!-- Results -->
      <div class="lg:col-span-2">
        <div v-if="loading" class="card p-6 bg-surface-100-800-token">
          <div class="flex items-center justify-center h-64">
            <div class="text-center">
              <div class="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-500 mx-auto mb-4"></div>
              <p class="text-lg text-surface-600-300-token">Analyzing compatibility...</p>
            </div>
          </div>
        </div>

        <div v-else-if="compatibilityData" class="space-y-6">
          <!-- Overall Score -->
          <div class="card p-6 bg-gradient-to-r from-primary-50 to-secondary-50 dark:from-surface-800 dark:to-surface-700">
            <div class="text-center">
              <h2 class="text-2xl font-bold mb-4 text-primary-600-300-token">Compatibility Score</h2>
              <div class="relative">
                <div class="text-6xl font-bold bg-gradient-to-r from-primary-600 to-secondary-600 bg-clip-text text-transparent">
                  {{ compatibilityData.total_score }}/36
                </div>
                <div class="mt-2">
                  <div class="w-full bg-surface-300-600-token rounded-full h-4">
                    <div
                      class="bg-gradient-to-r from-primary-500 to-secondary-500 h-4 rounded-full transition-all duration-1000"
                      :style="{ width: `${(compatibilityData.total_score / 36) * 100}%` }"
                    ></div>
                  </div>
                </div>
                <div class="mt-3 text-lg font-medium">
                  {{ getCompatibilityLevel(compatibilityData.total_score) }}
                </div>
              </div>
            </div>
          </div>

          <!-- Detailed Breakdown -->
          <div class="card p-6 bg-surface-100-800-token">
            <h2 class="text-xl font-bold mb-4 text-primary-600-300-token">Ashtakoota Analysis</h2>
            <div class="space-y-4">
              <div
                v-for="(score, category) in compatibilityData.detailed_scores"
                :key="category"
                class="flex items-center justify-between p-4 bg-surface-50-900-token rounded-lg"
              >
                <div class="flex-1">
                  <h3 class="font-medium text-primary-600-300-token">{{ formatCategoryName(category) }}</h3>
                  <p class="text-sm text-surface-600-300-token">{{ getCategoryDescription(category) }}</p>
                </div>
                <div class="text-right">
                  <div class="text-lg font-bold">{{ score.score }}/{{ score.max_score }}</div>
                  <div class="text-sm text-surface-600-300-token">
                    {{ Math.round((score.score / score.max_score) * 100) }}%
                  </div>
                </div>
              </div>
            </div>
          </div>

          <!-- Person Details -->
          <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
            <!-- Person 1 Chart -->
            <div class="card p-6 bg-surface-100-800-token">
              <h3 class="text-lg font-bold mb-4 text-primary-600-300-token">Person 1 - Chart Summary</h3>
              <div v-if="compatibilityData.person1_chart" class="space-y-3">
                <div class="flex justify-between">
                  <span class="text-surface-600-300-token">Sun Sign:</span>
                  <span class="font-medium">{{ getSignName(compatibilityData.person1_chart.planets?.SU?.sign) }}</span>
                </div>
                <div class="flex justify-between">
                  <span class="text-surface-600-300-token">Moon Sign:</span>
                  <span class="font-medium">{{ getSignName(compatibilityData.person1_chart.planets?.MO?.sign) }}</span>
                </div>
                <div class="flex justify-between">
                  <span class="text-surface-600-300-token">Ascendant:</span>
                  <span class="font-medium">{{ formatDegree(compatibilityData.person1_chart.ascendant) }}</span>
                </div>
                <div class="flex justify-between">
                  <span class="text-surface-600-300-token">Moon Nakshatra:</span>
                  <span class="font-medium">{{ compatibilityData.person1_chart.planets?.MO?.nakshatra || 'N/A' }}</span>
                </div>
              </div>
            </div>

            <!-- Person 2 Chart -->
            <div class="card p-6 bg-surface-100-800-token">
              <h3 class="text-lg font-bold mb-4 text-secondary-600-300-token">Person 2 - Chart Summary</h3>
              <div v-if="compatibilityData.person2_chart" class="space-y-3">
                <div class="flex justify-between">
                  <span class="text-surface-600-300-token">Sun Sign:</span>
                  <span class="font-medium">{{ getSignName(compatibilityData.person2_chart.planets?.SU?.sign) }}</span>
                </div>
                <div class="flex justify-between">
                  <span class="text-surface-600-300-token">Moon Sign:</span>
                  <span class="font-medium">{{ getSignName(compatibilityData.person2_chart.planets?.MO?.sign) }}</span>
                </div>
                <div class="flex justify-between">
                  <span class="text-surface-600-300-token">Ascendant:</span>
                  <span class="font-medium">{{ formatDegree(compatibilityData.person2_chart.ascendant) }}</span>
                </div>
                <div class="flex justify-between">
                  <span class="text-surface-600-300-token">Moon Nakshatra:</span>
                  <span class="font-medium">{{ compatibilityData.person2_chart.planets?.MO?.nakshatra || 'N/A' }}</span>
                </div>
              </div>
            </div>
          </div>

          <!-- Compatibility Insights -->
          <div v-if="compatibilityData.interpretation" class="card p-6 bg-surface-100-800-token">
            <h2 class="text-xl font-bold mb-4 text-primary-600-300-token">Compatibility Insights</h2>
            <div class="prose prose-lg dark:prose-invert">
              <p class="text-surface-600-300-token leading-relaxed">
                {{ compatibilityData.interpretation }}
              </p>
            </div>
          </div>
        </div>

        <!-- Empty State -->
        <div v-else class="card p-6 bg-surface-100-800-token">
          <div class="text-center py-12">
            <div class="text-6xl mb-4">💕</div>
            <h2 class="text-2xl font-bold text-surface-600-300-token mb-2">Analyze Relationship Compatibility</h2>
            <p class="text-surface-600-300-token">
              Fill in birth details for both partners to calculate compatibility using Vedic Guna Milan
            </p>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { astroAPI } from '@/services/api'
import { useNotifications } from '@/composables/useNotifications'
import PersonForm from '@/components/PersonForm.vue'

const { success, error } = useNotifications()

// Reactive state
const loading = ref(false)
const compatibilityData = ref(null)

// Form data
const person1Data = ref({
  year: null,
  month: null,
  day: null,
  hour: null,
  minute: null,
  latitude: null,
  longitude: null,
  timezone: ''
})

const person2Data = ref({
  year: null,
  month: null,
  day: null,
  hour: null,
  minute: null,
  latitude: null,
  longitude: null,
  timezone: ''
})

// Computed
const isFormValid = computed(() => {
  const validatePerson = (person) => {
    return person.year && person.month && person.day &&
           person.hour !== null && person.minute !== null &&
           person.latitude && person.longitude && person.timezone
  }
  return validatePerson(person1Data.value) && validatePerson(person2Data.value)
})

// Sign names
const signNames = [
  'Aries', 'Taurus', 'Gemini', 'Cancer', 'Leo', 'Virgo',
  'Libra', 'Scorpio', 'Sagittarius', 'Capricorn', 'Aquarius', 'Pisces'
]

// Category descriptions
const categoryDescriptions = {
  varna: 'Social and spiritual compatibility',
  vashya: 'Dominance and control in the relationship',
  tara: 'Birth star compatibility',
  yoni: 'Sexual and mental compatibility',
  graha_maitri: 'Planetary friendship',
  gana: 'Temperament and nature',
  bhakoot: 'Love and emotional compatibility',
  nadi: 'Health and progeny'
}

// Methods
const calculateCompatibility = async () => {
  if (!isFormValid.value) {
    error('Please fill in all required fields for both persons')
    return
  }

  loading.value = true
  try {
    const result = await astroAPI.calculateCompatibility(person1Data.value, person2Data.value)
    compatibilityData.value = result
    success('Compatibility analysis completed!')
  } catch (err) {
    error(`Failed to calculate compatibility: ${err.message}`)
  } finally {
    loading.value = false
  }
}

const fillSampleData = () => {
  person1Data.value = {
    year: 1990,
    month: 5,
    day: 15,
    hour: 14,
    minute: 30,
    latitude: 28.6139,
    longitude: 77.2090,
    timezone: 'Asia/Kolkata'
  }

  person2Data.value = {
    year: 1988,
    month: 8,
    day: 22,
    hour: 9,
    minute: 45,
    latitude: 19.0760,
    longitude: 72.8777,
    timezone: 'Asia/Kolkata'
  }
}

const clearAnalysis = () => {
  compatibilityData.value = null
  success('Analysis cleared')
}

// Utility functions
const getSignName = (signNumber) => signNames[signNumber - 1] || `Sign ${signNumber}`

const formatDegree = (longitude) => {
  if (typeof longitude !== 'number') return 'N/A'
  const degrees = Math.floor(longitude)
  const minutes = Math.floor((longitude - degrees) * 60)
  return `${degrees}°${minutes}'`
}

const formatCategoryName = (category) => {
  return category.replace(/_/g, ' ').replace(/\b\w/g, l => l.toUpperCase())
}

const getCategoryDescription = (category) => {
  return categoryDescriptions[category] || 'Compatibility factor'
}

const getCompatibilityLevel = (score) => {
  if (score >= 27) return 'Excellent Compatibility'
  if (score >= 20) return 'Good Compatibility'
  if (score >= 15) return 'Average Compatibility'
  return 'Poor Compatibility'
}
</script>