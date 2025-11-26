<template>
  <div class="space-y-6">
    <!-- Page Header -->
    <div class="flex flex-col lg:flex-row lg:items-center lg:justify-between">
      <div>
        <h1 class="text-3xl font-bold text-primary-600-300-token">Consult an Astrologer</h1>
        <p class="text-surface-600-300-token mt-1">
          Get personalized astrological guidance from our expert Vedic astrologers
        </p>
      </div>
    </div>

    <!-- Setup Phase: No session yet -->
    <div v-if="!sessionActive" class="grid grid-cols-1 lg:grid-cols-2 gap-6">
      <!-- Birth Data Form -->
      <div class="card p-6 bg-surface-100-800-token">
        <h2 class="text-xl font-bold mb-4 text-primary-600-300-token">Your Birth Information</h2>

        <form @submit.prevent="startSession" class="space-y-4">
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
          <div class="grid grid-cols-2 gap-3">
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

          <!-- Quick Fill -->
          <div class="flex gap-2">
            <button type="button" @click="fillSampleData" class="btn btn-sm variant-ghost-secondary">
              Sample Data
            </button>
            <button type="button" @click="useCurrentLocation" class="btn btn-sm variant-ghost-tertiary">
              Current Location
            </button>
          </div>
        </form>
      </div>

      <!-- Persona Selection -->
      <div class="card p-6 bg-surface-100-800-token">
        <h2 class="text-xl font-bold mb-4 text-primary-600-300-token">Choose Your Astrologer</h2>

        <div v-if="personasLoading" class="flex items-center justify-center h-32">
          <div class="animate-spin rounded-full h-8 w-8 border-b-2 border-primary-500"></div>
        </div>

        <div v-else class="space-y-3">
          <div
            v-for="persona in personas"
            :key="persona.id"
            @click="selectedPersona = persona.id"
            :class="[
              'p-4 rounded-lg border-2 cursor-pointer transition-all',
              selectedPersona === persona.id
                ? 'border-primary-500 bg-primary-500/10'
                : 'border-surface-300-600-token hover:border-surface-400-500-token'
            ]"
          >
            <div class="flex items-start gap-3">
              <div
                class="w-12 h-12 rounded-full flex items-center justify-center text-2xl"
                :style="{ backgroundColor: persona.color + '20' }"
              >
                {{ getPersonaEmoji(persona.id) }}
              </div>
              <div class="flex-1">
                <h3 class="font-bold" :style="{ color: persona.color }">{{ persona.name }}</h3>
                <p class="text-sm text-surface-600-300-token">{{ persona.title }}</p>
                <p class="text-xs text-surface-500 mt-1">{{ persona.style }}</p>
                <div class="flex flex-wrap gap-1 mt-2">
                  <span
                    v-for="skill in persona.expertise"
                    :key="skill"
                    class="px-2 py-0.5 text-xs rounded-full bg-surface-200-700-token"
                  >
                    {{ skill }}
                  </span>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- Start Session Button -->
        <button
          @click="startSession"
          :disabled="!canStartSession || sessionLoading"
          class="btn variant-filled-primary w-full mt-6"
        >
          {{ sessionLoading ? 'Starting Session...' : 'Start Consultation' }}
        </button>
      </div>
    </div>

    <!-- Active Session: Chat Interface -->
    <div v-else class="grid grid-cols-1 lg:grid-cols-4 gap-6">
      <!-- Chart Summary Sidebar -->
      <div class="lg:col-span-1 space-y-4">
        <!-- Current Persona -->
        <div class="card p-4 bg-surface-100-800-token">
          <div class="flex items-center gap-3">
            <div
              class="w-12 h-12 rounded-full flex items-center justify-center text-2xl"
              :style="{ backgroundColor: currentPersona?.color + '20' }"
            >
              {{ getPersonaEmoji(currentPersona?.id) }}
            </div>
            <div>
              <h3 class="font-bold" :style="{ color: currentPersona?.color }">
                {{ currentPersona?.name }}
              </h3>
              <p class="text-xs text-surface-600-300-token">{{ currentPersona?.title }}</p>
            </div>
          </div>
        </div>

        <!-- Chart Summary -->
        <div class="card p-4 bg-surface-100-800-token">
          <h3 class="font-bold text-primary-600-300-token mb-3">Your Chart</h3>
          <div class="space-y-2 text-sm">
            <div class="flex justify-between">
              <span class="text-surface-600-300-token">Ascendant:</span>
              <span class="font-medium">{{ chartSummary?.ascendant }}</span>
            </div>
            <div class="flex justify-between">
              <span class="text-surface-600-300-token">Sun:</span>
              <span class="font-medium">{{ chartSummary?.sun_sign }}</span>
            </div>
            <div class="flex justify-between">
              <span class="text-surface-600-300-token">Moon:</span>
              <span class="font-medium">{{ chartSummary?.moon_sign }}</span>
            </div>
            <div class="flex justify-between">
              <span class="text-surface-600-300-token">Nakshatra:</span>
              <span class="font-medium">{{ chartSummary?.moon_nakshatra }}</span>
            </div>
            <div class="flex justify-between">
              <span class="text-surface-600-300-token">Dasha:</span>
              <span class="font-medium">{{ chartSummary?.current_dasha }}</span>
            </div>
            <div class="flex justify-between">
              <span class="text-surface-600-300-token">Yogas:</span>
              <span class="font-medium">{{ chartSummary?.yoga_count }}</span>
            </div>
          </div>
        </div>

        <!-- Quick Questions -->
        <div class="card p-4 bg-surface-100-800-token">
          <h3 class="font-bold text-primary-600-300-token mb-3">Quick Questions</h3>
          <div class="space-y-2">
            <button
              v-for="q in quickQuestions"
              :key="q"
              @click="sendMessage(q)"
              :disabled="chatLoading"
              class="btn btn-sm variant-ghost-surface w-full text-left text-xs"
            >
              {{ q }}
            </button>
          </div>
        </div>

        <!-- End Session -->
        <button @click="endSession" class="btn variant-ghost-error w-full">
          End Session
        </button>
      </div>

      <!-- Chat Interface -->
      <div class="lg:col-span-3">
        <div class="card bg-surface-100-800-token h-[calc(100vh-250px)] flex flex-col">
          <!-- Chat Messages -->
          <div ref="chatContainer" class="flex-1 overflow-y-auto p-4 space-y-4">
            <!-- Welcome Message -->
            <div v-if="messages.length === 0" class="text-center py-8">
              <div class="text-4xl mb-4">{{ getPersonaEmoji(currentPersona?.id) }}</div>
              <h3 class="text-xl font-bold text-primary-600-300-token mb-2">
                Namaste! I am {{ currentPersona?.name }}
              </h3>
              <p class="text-surface-600-300-token max-w-md mx-auto">
                I've analyzed your birth chart. Ask me anything about your life path,
                career, relationships, health, or spiritual journey.
              </p>
            </div>

            <!-- Messages -->
            <div
              v-for="(msg, index) in messages"
              :key="index"
              :class="[
                'flex',
                msg.role === 'user' ? 'justify-end' : 'justify-start'
              ]"
            >
              <div
                :class="[
                  'max-w-[80%] p-4 rounded-lg',
                  msg.role === 'user'
                    ? 'bg-primary-500 text-white'
                    : 'bg-surface-200-700-token'
                ]"
              >
                <p class="whitespace-pre-wrap">{{ msg.content }}</p>

                <!-- Follow-up questions -->
                <div v-if="msg.follow_ups?.length && index === messages.length - 1" class="mt-4 pt-3 border-t border-surface-300-600-token">
                  <p class="text-xs opacity-75 mb-2">You might also ask:</p>
                  <div class="flex flex-wrap gap-2">
                    <button
                      v-for="followUp in msg.follow_ups"
                      :key="followUp"
                      @click="sendMessage(followUp)"
                      :disabled="chatLoading"
                      class="btn btn-sm variant-ghost-surface text-xs"
                    >
                      {{ followUp }}
                    </button>
                  </div>
                </div>
              </div>
            </div>

            <!-- Loading indicator -->
            <div v-if="chatLoading" class="flex justify-start">
              <div class="bg-surface-200-700-token p-4 rounded-lg">
                <div class="flex items-center gap-2">
                  <div class="animate-spin rounded-full h-4 w-4 border-b-2 border-primary-500"></div>
                  <span class="text-sm text-surface-600-300-token">{{ currentPersona?.name }} is consulting your chart...</span>
                </div>
              </div>
            </div>
          </div>

          <!-- Chat Input -->
          <div class="p-4 border-t border-surface-300-600-token">
            <form @submit.prevent="sendCurrentMessage" class="flex gap-3">
              <input
                v-model="currentMessage"
                type="text"
                placeholder="Ask about your chart..."
                class="input flex-1"
                :disabled="chatLoading"
              />
              <button
                type="submit"
                :disabled="!currentMessage.trim() || chatLoading"
                class="btn variant-filled-primary"
              >
                Send
              </button>
            </form>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, nextTick, watch } from 'vue'
import { astroAPI } from '@/services/api'
import { useNotifications } from '@/composables/useNotifications'

const { success, error } = useNotifications()

// State
const personasLoading = ref(true)
const sessionLoading = ref(false)
const chatLoading = ref(false)
const personas = ref([])
const selectedPersona = ref('modern')
const sessionToken = ref(null)
const chartSummary = ref(null)
const currentPersona = ref(null)
const messages = ref([])
const currentMessage = ref('')
const chatContainer = ref(null)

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

// Quick questions
const quickQuestions = [
  'What career path suits me best?',
  'When is a good time for marriage?',
  'What are my key strengths?',
  'How is my health outlook?',
  'What spiritual practices suit me?'
]

// Computed
const sessionActive = computed(() => !!sessionToken.value)

const canStartSession = computed(() => {
  const d = birthData.value
  return d.year && d.month && d.day && d.hour !== null && d.minute !== null &&
         d.latitude && d.longitude && d.timezone && selectedPersona.value
})

// Persona emoji mapping
const getPersonaEmoji = (id) => {
  const emojis = {
    traditional: '🕉️',
    modern: '🔬',
    spiritual: '🧘',
    career: '💼',
    relationship: '👵',
    predictive: '📊'
  }
  return emojis[id] || '⭐'
}

// Methods
const loadPersonas = async () => {
  try {
    const response = await astroAPI.getAgentPersonas()
    personas.value = response.personas
  } catch (err) {
    error(`Failed to load personas: ${err.message}`)
  } finally {
    personasLoading.value = false
  }
}

const startSession = async () => {
  if (!canStartSession.value) {
    error('Please fill in all birth details and select a persona')
    return
  }

  sessionLoading.value = true
  try {
    const response = await astroAPI.createAgentSession(birthData.value, selectedPersona.value)
    sessionToken.value = response.session_token
    chartSummary.value = response.chart_summary
    currentPersona.value = response.persona
    messages.value = []
    success('Session started successfully!')
  } catch (err) {
    error(`Failed to start session: ${err.message}`)
  } finally {
    sessionLoading.value = false
  }
}

const sendCurrentMessage = () => {
  if (currentMessage.value.trim()) {
    sendMessage(currentMessage.value)
    currentMessage.value = ''
  }
}

const sendMessage = async (message) => {
  if (!message.trim() || chatLoading.value) return

  // Add user message
  messages.value.push({ role: 'user', content: message })

  // Scroll to bottom
  await nextTick()
  scrollToBottom()

  chatLoading.value = true
  try {
    const history = messages.value.slice(0, -1).map(m => ({
      role: m.role,
      content: m.content
    }))

    const response = await astroAPI.agentChat(sessionToken.value, message, history)

    // Update session token
    sessionToken.value = response.session_token

    // Add assistant message
    messages.value.push({
      role: 'assistant',
      content: response.response,
      follow_ups: response.follow_ups,
      category: response.category,
      insights: response.insights
    })

    // Scroll to bottom
    await nextTick()
    scrollToBottom()
  } catch (err) {
    error(`Failed to get response: ${err.message}`)
    // Remove user message on error
    messages.value.pop()
  } finally {
    chatLoading.value = false
  }
}

const scrollToBottom = () => {
  if (chatContainer.value) {
    chatContainer.value.scrollTop = chatContainer.value.scrollHeight
  }
}

const endSession = () => {
  sessionToken.value = null
  chartSummary.value = null
  currentPersona.value = null
  messages.value = []
  currentMessage.value = ''
  success('Session ended')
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
      () => {
        error('Failed to get current location')
      }
    )
  } else {
    error('Geolocation is not supported by this browser')
  }
}

// Watch for new messages to auto-scroll
watch(messages, () => {
  nextTick(() => scrollToBottom())
}, { deep: true })

// Initialize
onMounted(() => {
  loadPersonas()
})
</script>
