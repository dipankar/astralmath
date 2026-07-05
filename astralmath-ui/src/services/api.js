import axios from 'axios'

// Create axios instance with base configuration
const api = axios.create({
  baseURL: 'http://localhost:8001',
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json'
  }
})

// Request interceptor for logging
api.interceptors.request.use(
  (config) => {
    console.log(`Making ${config.method?.toUpperCase()} request to ${config.url}`)
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

// Response interceptor for error handling
api.interceptors.response.use(
  (response) => {
    return response.data
  },
  (error) => {
    console.error('API Error:', error.response?.data || error.message)

    // Handle specific error cases
    if (error.response?.status === 422) {
      throw new Error('Invalid input data. Please check your form fields.')
    } else if (error.response?.status === 500) {
      throw new Error('Server error. Please try again later.')
    } else if (error.code === 'ECONNREFUSED') {
      throw new Error('Cannot connect to AstralMath service. Please ensure the API server is running.')
    }

    throw new Error(error.response?.data?.detail || error.message || 'An unexpected error occurred')
  }
)

// API service methods
export const astroAPI = {
  // Health check
  async healthCheck() {
    return await api.get('/health')
  },

  // Generate birth chart
  async generateChart(birthData) {
    return await api.post('/chart', birthData)
  },

  // Get chart interpretation
  async getChartInterpretation(birthData) {
    return await api.post('/chart/interpretation', birthData)
  },

  // Get detailed planet information
  async getPlanetDetails(birthData) {
    return await api.post('/planets/detail', birthData)
  },

  // Calculate compatibility
  async calculateCompatibility(person1, person2) {
    return await api.post('/compatibility', {
      person1,
      person2
    })
  },

  // Get Ashtakavarga analysis
  async getAshtakavarga(birthData) {
    return await api.post('/ashtakavarga', birthData)
  },

  // Get Jaimini analysis
  async getJaiminiAnalysis(birthData) {
    return await api.post('/jaimini', birthData)
  },

  // Get Shadbala (planetary strength)
  async getShadbala(birthData) {
    return await api.post('/shadbala', birthData)
  },

  // Get transit analysis
  async getTransits(birthData, futureDate) {
    return await api.post('/transits', { ...birthData, future_date: futureDate })
  },

  // Get current planetary positions
  async getCurrentPositions(latitude, longitude) {
    return await api.get(`/planets/current?lat=${latitude}&lon=${longitude}`)
  },

  // Get LLM expert interpretation
  async getExpertInterpretation(birthData, query) {
    return await api.post('/expert/interpret', { birth_data: birthData, query })
  },

  // Agent API methods

  // Get available agent personas
  async getAgentPersonas() {
    return await api.get('/agent/personas')
  },

  // Create a new agent session
  async createAgentSession(birthData, personaId = 'modern') {
    return await api.post('/agent/session', {
      birth_data: birthData,
      persona_id: personaId
    })
  },

  // Send a chat message to the agent
  async agentChat(sessionToken, message, conversationHistory = [], useFullPipeline = true) {
    return await api.post('/agent/chat', {
      session_token: sessionToken,
      message: message,
      conversation_history: conversationHistory,
      use_full_pipeline: useFullPipeline
    })
  },

  // Validate agent session
  async validateAgentSession(sessionToken) {
    return await api.post('/agent/session/validate', {
      session_token: sessionToken
    })
  }
}

export default astroAPI