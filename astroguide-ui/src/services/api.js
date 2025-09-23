import axios from 'axios'

// Create axios instance with base configuration
const api = axios.create({
  baseURL: 'http://localhost:8000',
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
      throw new Error('Cannot connect to AstroGuide service. Please ensure the API server is running.')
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

  // Calculate compatibility
  async calculateCompatibility(person1, person2) {
    return await api.post('/compatibility', {
      person1,
      person2
    })
  },

  // Get current planetary positions
  async getCurrentPositions(latitude, longitude) {
    return await api.get(`/planets/current?lat=${latitude}&lon=${longitude}`)
  },

  // Get transit analysis
  async getTransits(birthData) {
    return await api.post('/transits', birthData)
  }
}

export default astroAPI