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
          <!-- Tab Navigation -->
          <div class="card bg-surface-100-800-token">
            <div class="flex flex-wrap border-b border-surface-300-600-token">
              <button
                v-for="tab in tabs"
                :key="tab.id"
                @click="activeTab = tab.id"
                :class="[
                  'px-4 py-3 text-sm font-medium transition-colors',
                  activeTab === tab.id
                    ? 'text-primary-500 border-b-2 border-primary-500'
                    : 'text-surface-600-300-token hover:text-primary-400'
                ]"
              >
                {{ tab.label }}
              </button>
            </div>
          </div>

          <!-- Tab Content -->
          <!-- Overview Tab -->
          <div v-if="activeTab === 'overview'" class="space-y-6">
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
                    {{ getSignName(house.sign) }}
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

          <!-- Interpretation Tab -->
          <div v-if="activeTab === 'interpretation'" class="space-y-6">
            <div v-if="interpretationLoading" class="card p-6 bg-surface-100-800-token">
              <div class="flex items-center justify-center h-32">
                <div class="animate-spin rounded-full h-8 w-8 border-b-2 border-primary-500"></div>
              </div>
            </div>
            <div v-else-if="interpretationData" class="space-y-6">
              <div class="card p-6 bg-surface-100-800-token">
                <h2 class="text-xl font-bold mb-4 text-primary-600-300-token">Ascendant Interpretation</h2>
                <p class="text-surface-600-300-token">{{ interpretationData.ascendant }}</p>
              </div>

              <div class="card p-6 bg-surface-100-800-token">
                <h2 class="text-xl font-bold mb-4 text-primary-600-300-token">Planetary Interpretations</h2>
                <div class="space-y-4">
                  <div
                    v-for="(interp, planet) in interpretationData.planetary_positions"
                    :key="planet"
                    class="p-4 bg-surface-50-900-token rounded-lg"
                  >
                    <h3 class="font-bold text-primary-500 mb-2">{{ getPlanetName(planet) }}</h3>
                    <p class="text-sm text-surface-600-300-token">{{ interp }}</p>
                  </div>
                </div>
              </div>

              <div v-if="interpretationData.yogas?.length" class="card p-6 bg-surface-100-800-token">
                <h2 class="text-xl font-bold mb-4 text-primary-600-300-token">Yoga Interpretations</h2>
                <ul class="space-y-2">
                  <li v-for="(yoga, index) in interpretationData.yogas" :key="index" class="text-surface-600-300-token">
                    {{ yoga }}
                  </li>
                </ul>
              </div>
            </div>
            <div v-else class="card p-6 bg-surface-100-800-token text-center">
              <button @click="loadInterpretation" class="btn variant-filled-primary">
                Load Interpretation
              </button>
            </div>
          </div>

          <!-- Planet Details Tab -->
          <div v-if="activeTab === 'planets'" class="space-y-6">
            <div v-if="planetDetailsLoading" class="card p-6 bg-surface-100-800-token">
              <div class="flex items-center justify-center h-32">
                <div class="animate-spin rounded-full h-8 w-8 border-b-2 border-primary-500"></div>
              </div>
            </div>
            <div v-else-if="planetDetails" class="space-y-4">
              <div
                v-for="planet in planetDetails"
                :key="planet.name"
                class="card p-6 bg-surface-100-800-token"
              >
                <div class="flex items-start justify-between">
                  <div>
                    <h3 class="text-lg font-bold text-primary-500">{{ getPlanetName(planet.name) }}</h3>
                    <div class="text-sm text-surface-600-300-token mt-1">
                      {{ getSignName(planet.sign) }} | House {{ planet.house }} | {{ planet.nakshatra }}
                    </div>
                  </div>
                  <div class="text-right">
                    <div class="text-lg font-mono">{{ formatDegree(planet.longitude) }}</div>
                  </div>
                </div>
                <p class="mt-4 text-surface-600-300-token">{{ planet.interpretation }}</p>
              </div>
            </div>
            <div v-else class="card p-6 bg-surface-100-800-token text-center">
              <button @click="loadPlanetDetails" class="btn variant-filled-primary">
                Load Planet Details
              </button>
            </div>
          </div>

          <!-- Ashtakavarga Tab -->
          <div v-if="activeTab === 'ashtakavarga'" class="space-y-6">
            <div v-if="ashtakavargaLoading" class="card p-6 bg-surface-100-800-token">
              <div class="flex items-center justify-center h-32">
                <div class="animate-spin rounded-full h-8 w-8 border-b-2 border-primary-500"></div>
              </div>
            </div>
            <div v-else-if="ashtakavargaData" class="space-y-6">
              <!-- Sarvashtakavarga Chart -->
              <div class="card p-6 bg-surface-100-800-token">
                <h2 class="text-xl font-bold mb-4 text-primary-600-300-token">Sarvashtakavarga (Total Points)</h2>
                <div class="grid grid-cols-4 lg:grid-cols-6 gap-3">
                  <div
                    v-for="(score, index) in ashtakavargaData.sarvashtakavarga"
                    :key="index"
                    :class="[
                      'p-3 rounded-lg text-center',
                      score >= 30 ? 'bg-success-500/20 text-success-500' :
                      score >= 25 ? 'bg-warning-500/20 text-warning-500' :
                      'bg-error-500/20 text-error-500'
                    ]"
                  >
                    <div class="text-xs text-surface-600-300-token">House {{ index + 1 }}</div>
                    <div class="text-2xl font-bold">{{ score }}</div>
                  </div>
                </div>
              </div>

              <!-- Individual Planet Scores -->
              <div class="card p-6 bg-surface-100-800-token">
                <h2 class="text-xl font-bold mb-4 text-primary-600-300-token">Planet-wise Ashtakavarga</h2>
                <div class="overflow-x-auto">
                  <table class="table w-full">
                    <thead>
                      <tr class="bg-surface-200-700-token">
                        <th>Planet</th>
                        <th v-for="h in 12" :key="h" class="text-center">H{{ h }}</th>
                        <th class="text-center">Total</th>
                      </tr>
                    </thead>
                    <tbody>
                      <tr v-for="(scores, planet) in ashtakavargaData.planet_scores" :key="planet">
                        <td class="font-medium">{{ getPlanetName(planet) }}</td>
                        <td v-for="(score, idx) in scores" :key="idx" class="text-center">
                          <span :class="score >= 4 ? 'text-success-500' : score <= 2 ? 'text-error-500' : ''">
                            {{ score }}
                          </span>
                        </td>
                        <td class="text-center font-bold">{{ scores.reduce((a, b) => a + b, 0) }}</td>
                      </tr>
                    </tbody>
                  </table>
                </div>
              </div>

              <!-- Interpretations -->
              <div class="card p-6 bg-surface-100-800-token">
                <h2 class="text-xl font-bold mb-4 text-primary-600-300-token">Ashtakavarga Analysis</h2>
                <div class="space-y-3">
                  <div
                    v-for="(interp, planet) in ashtakavargaData.interpretation"
                    :key="planet"
                    class="p-3 bg-surface-50-900-token rounded-lg"
                  >
                    <span class="font-medium text-primary-500">{{ getPlanetName(planet) }}:</span>
                    <span class="text-surface-600-300-token ml-2">{{ interp }}</span>
                  </div>
                </div>
              </div>
            </div>
            <div v-else class="card p-6 bg-surface-100-800-token text-center">
              <button @click="loadAshtakavarga" class="btn variant-filled-primary">
                Load Ashtakavarga
              </button>
            </div>
          </div>

          <!-- Jaimini Tab -->
          <div v-if="activeTab === 'jaimini'" class="space-y-6">
            <div v-if="jaiminiLoading" class="card p-6 bg-surface-100-800-token">
              <div class="flex items-center justify-center h-32">
                <div class="animate-spin rounded-full h-8 w-8 border-b-2 border-primary-500"></div>
              </div>
            </div>
            <div v-else-if="jaiminiData" class="space-y-6">
              <!-- Chara Karakas -->
              <div class="card p-6 bg-surface-100-800-token">
                <h2 class="text-xl font-bold mb-4 text-primary-600-300-token">Chara Karakas (Variable Significators)</h2>
                <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
                  <div
                    v-for="(planet, karaka) in jaiminiData.chara_karakas"
                    :key="karaka"
                    class="p-4 bg-surface-50-900-token rounded-lg"
                  >
                    <div class="font-bold text-primary-500">{{ karaka }}</div>
                    <div class="text-lg">{{ getPlanetName(planet) }}</div>
                    <p v-if="jaiminiData.interpretation[karaka]" class="text-sm text-surface-600-300-token mt-2">
                      {{ jaiminiData.interpretation[karaka] }}
                    </p>
                  </div>
                </div>
              </div>

              <!-- Special Lagnas -->
              <div class="card p-6 bg-surface-100-800-token">
                <h2 class="text-xl font-bold mb-4 text-primary-600-300-token">Special Lagnas</h2>
                <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
                  <div class="p-4 bg-surface-50-900-token rounded-lg">
                    <div class="font-bold text-primary-500">Pada Lagna</div>
                    <div class="text-lg">{{ formatDegree(jaiminiData.pada_lagna) }}</div>
                    <p class="text-sm text-surface-600-300-token mt-2">
                      Indicates the image you project to the world and your public persona.
                    </p>
                  </div>
                  <div class="p-4 bg-surface-50-900-token rounded-lg">
                    <div class="font-bold text-primary-500">Upapada Lagna</div>
                    <div class="text-lg">{{ formatDegree(jaiminiData.upapada_lagna) }}</div>
                    <p class="text-sm text-surface-600-300-token mt-2">
                      Indicates spouse characteristics and marriage-related matters.
                    </p>
                  </div>
                </div>
              </div>
            </div>
            <div v-else class="card p-6 bg-surface-100-800-token text-center">
              <button @click="loadJaimini" class="btn variant-filled-primary">
                Load Jaimini Analysis
              </button>
            </div>
          </div>

          <!-- Shadbala Tab -->
          <div v-if="activeTab === 'shadbala'" class="space-y-6">
            <div v-if="shadbalaLoading" class="card p-6 bg-surface-100-800-token">
              <div class="flex items-center justify-center h-32">
                <div class="animate-spin rounded-full h-8 w-8 border-b-2 border-primary-500"></div>
              </div>
            </div>
            <div v-else-if="shadbalaData" class="space-y-6">
              <!-- Strength Overview -->
              <div class="card p-6 bg-surface-100-800-token">
                <h2 class="text-xl font-bold mb-4 text-primary-600-300-token">Planetary Strength (Shadbala)</h2>
                <div class="space-y-4">
                  <div
                    v-for="(strength, planet) in shadbalaData.strengths"
                    :key="planet"
                    class="flex items-center gap-4"
                  >
                    <div class="w-24 font-medium">{{ getPlanetName(planet) }}</div>
                    <div class="flex-1">
                      <div class="h-6 bg-surface-200-700-token rounded-full overflow-hidden">
                        <div
                          :class="[
                            'h-full rounded-full transition-all',
                            strength >= 40 ? 'bg-success-500' :
                            strength >= 30 ? 'bg-primary-500' :
                            strength >= 20 ? 'bg-warning-500' :
                            'bg-error-500'
                          ]"
                          :style="{ width: `${Math.min(100, strength * 2)}%` }"
                        ></div>
                      </div>
                    </div>
                    <div class="w-16 text-right font-mono">{{ strength.toFixed(1) }}</div>
                  </div>
                </div>
              </div>

              <!-- Interpretations -->
              <div class="card p-6 bg-surface-100-800-token">
                <h2 class="text-xl font-bold mb-4 text-primary-600-300-token">Strength Analysis</h2>
                <div class="space-y-3">
                  <div
                    v-for="(interp, planet) in shadbalaData.interpretation"
                    :key="planet"
                    class="p-3 bg-surface-50-900-token rounded-lg"
                  >
                    <span class="font-medium text-primary-500">{{ getPlanetName(planet) }}:</span>
                    <span class="text-surface-600-300-token ml-2">{{ interp }}</span>
                  </div>
                </div>
              </div>
            </div>
            <div v-else class="card p-6 bg-surface-100-800-token text-center">
              <button @click="loadShadbala" class="btn variant-filled-primary">
                Load Shadbala Analysis
              </button>
            </div>
          </div>

          <!-- Transits Tab -->
          <div v-if="activeTab === 'transits'" class="space-y-6">
            <div class="card p-6 bg-surface-100-800-token">
              <h2 class="text-xl font-bold mb-4 text-primary-600-300-token">Transit Analysis</h2>
              <div class="flex gap-4 mb-4">
                <input
                  v-model="transitDate"
                  type="date"
                  class="input flex-1"
                />
                <button @click="loadTransits" :disabled="transitLoading" class="btn variant-filled-primary">
                  {{ transitLoading ? 'Loading...' : 'Calculate Transits' }}
                </button>
              </div>
            </div>

            <div v-if="transitData" class="space-y-6">
              <div class="card p-6 bg-surface-100-800-token">
                <h3 class="text-lg font-bold mb-4 text-primary-600-300-token">
                  Transit Positions for {{ formatDate(transitData.transit_date) }}
                </h3>
                <div class="overflow-x-auto">
                  <table class="table w-full">
                    <thead>
                      <tr class="bg-surface-200-700-token">
                        <th>Planet</th>
                        <th>Transit Sign</th>
                        <th>Transit House</th>
                        <th>Natal Sign</th>
                      </tr>
                    </thead>
                    <tbody>
                      <tr v-for="(pos, planet) in transitData.positions" :key="planet">
                        <td class="font-medium">{{ getPlanetName(planet) }}</td>
                        <td>{{ getSignName(pos.sign) }}</td>
                        <td>{{ pos.house }}</td>
                        <td>{{ getSignName(pos.natal_sign) }}</td>
                      </tr>
                    </tbody>
                  </table>
                </div>
              </div>

              <div v-if="transitData.interpretations?.length" class="card p-6 bg-surface-100-800-token">
                <h3 class="text-lg font-bold mb-4 text-primary-600-300-token">Transit Interpretations</h3>
                <ul class="space-y-2">
                  <li
                    v-for="(interp, index) in transitData.interpretations"
                    :key="index"
                    class="p-3 bg-surface-50-900-token rounded-lg text-surface-600-300-token"
                  >
                    {{ interp }}
                  </li>
                </ul>
              </div>
            </div>
          </div>

          <!-- Expert Tab -->
          <div v-if="activeTab === 'expert'" class="space-y-6">
            <div class="card p-6 bg-surface-100-800-token">
              <h2 class="text-xl font-bold mb-4 text-primary-600-300-token">Expert Consultation</h2>
              <p class="text-surface-600-300-token mb-4">
                Ask our Vedic astrology expert any question about your chart.
              </p>
              <div class="flex gap-4">
                <input
                  v-model="expertQuery"
                  type="text"
                  placeholder="e.g., What career path suits me best?"
                  class="input flex-1"
                  @keyup.enter="askExpert"
                />
                <button @click="askExpert" :disabled="expertLoading" class="btn variant-filled-primary">
                  {{ expertLoading ? 'Thinking...' : 'Ask Expert' }}
                </button>
              </div>
            </div>

            <div v-if="expertResponse" class="card p-6 bg-surface-100-800-token">
              <h3 class="text-lg font-bold mb-4 text-primary-600-300-token">Expert Response</h3>
              <div class="prose prose-invert max-w-none">
                <p class="text-surface-600-300-token whitespace-pre-wrap">{{ expertResponse.interpretation }}</p>
              </div>
              <div v-if="expertResponse.confidence" class="mt-4 text-sm text-surface-500">
                {{ expertResponse.confidence }}
              </div>
            </div>
          </div>
        </div>

        <!-- Empty State -->
        <div v-else class="card p-6 bg-surface-100-800-token">
          <div class="text-center py-12">
            <div class="text-6xl mb-4">&#11088;</div>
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
import { ref, onMounted, watch } from 'vue'
import { useRoute } from 'vue-router'
import { astroAPI } from '@/services/api'
import { useNotifications } from '@/composables/useNotifications'

const route = useRoute()
const { success, error } = useNotifications()

// Reactive state
const loading = ref(false)
const chartData = ref(null)
const activeTab = ref('overview')

// Tab-specific data
const interpretationData = ref(null)
const interpretationLoading = ref(false)
const planetDetails = ref(null)
const planetDetailsLoading = ref(false)
const ashtakavargaData = ref(null)
const ashtakavargaLoading = ref(false)
const jaiminiData = ref(null)
const jaiminiLoading = ref(false)
const shadbalaData = ref(null)
const shadbalaLoading = ref(false)
const transitData = ref(null)
const transitLoading = ref(false)
const transitDate = ref(new Date().toISOString().split('T')[0])
const expertQuery = ref('')
const expertResponse = ref(null)
const expertLoading = ref(false)

// Tabs configuration
const tabs = [
  { id: 'overview', label: 'Overview' },
  { id: 'interpretation', label: 'Interpretation' },
  { id: 'planets', label: 'Planet Details' },
  { id: 'ashtakavarga', label: 'Ashtakavarga' },
  { id: 'jaimini', label: 'Jaimini' },
  { id: 'shadbala', label: 'Shadbala' },
  { id: 'transits', label: 'Transits' },
  { id: 'expert', label: 'Expert Analysis' }
]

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
  // Reset all tab data
  interpretationData.value = null
  planetDetails.value = null
  ashtakavargaData.value = null
  jaiminiData.value = null
  shadbalaData.value = null
  transitData.value = null
  expertResponse.value = null

  try {
    const result = await astroAPI.generateChart(birthData.value)
    chartData.value = result
    activeTab.value = 'overview'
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

const loadInterpretation = async () => {
  interpretationLoading.value = true
  try {
    interpretationData.value = await astroAPI.getChartInterpretation(birthData.value)
  } catch (err) {
    error(`Failed to load interpretation: ${err.message}`)
  } finally {
    interpretationLoading.value = false
  }
}

const loadPlanetDetails = async () => {
  planetDetailsLoading.value = true
  try {
    planetDetails.value = await astroAPI.getPlanetDetails(birthData.value)
  } catch (err) {
    error(`Failed to load planet details: ${err.message}`)
  } finally {
    planetDetailsLoading.value = false
  }
}

const loadAshtakavarga = async () => {
  ashtakavargaLoading.value = true
  try {
    ashtakavargaData.value = await astroAPI.getAshtakavarga(birthData.value)
  } catch (err) {
    error(`Failed to load Ashtakavarga: ${err.message}`)
  } finally {
    ashtakavargaLoading.value = false
  }
}

const loadJaimini = async () => {
  jaiminiLoading.value = true
  try {
    jaiminiData.value = await astroAPI.getJaiminiAnalysis(birthData.value)
  } catch (err) {
    error(`Failed to load Jaimini analysis: ${err.message}`)
  } finally {
    jaiminiLoading.value = false
  }
}

const loadShadbala = async () => {
  shadbalaLoading.value = true
  try {
    shadbalaData.value = await astroAPI.getShadbala(birthData.value)
  } catch (err) {
    error(`Failed to load Shadbala: ${err.message}`)
  } finally {
    shadbalaLoading.value = false
  }
}

const loadTransits = async () => {
  transitLoading.value = true
  try {
    transitData.value = await astroAPI.getTransits(birthData.value, transitDate.value)
  } catch (err) {
    error(`Failed to load transits: ${err.message}`)
  } finally {
    transitLoading.value = false
  }
}

const askExpert = async () => {
  if (!expertQuery.value.trim()) {
    error('Please enter a question')
    return
  }
  expertLoading.value = true
  try {
    expertResponse.value = await astroAPI.getExpertInterpretation(birthData.value, expertQuery.value)
  } catch (err) {
    error(`Failed to get expert response: ${err.message}`)
  } finally {
    expertLoading.value = false
  }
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

const clearChart = () => {
  chartData.value = null
  interpretationData.value = null
  planetDetails.value = null
  ashtakavargaData.value = null
  jaiminiData.value = null
  shadbalaData.value = null
  transitData.value = null
  expertResponse.value = null
  activeTab.value = 'overview'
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

// Watch for tab changes to auto-load data
watch(activeTab, (newTab) => {
  // Only auto-load if we have chart data
  if (!chartData.value) return

  switch (newTab) {
    case 'interpretation':
      if (!interpretationData.value && !interpretationLoading.value) {
        loadInterpretation()
      }
      break
    case 'planets':
      if (!planetDetails.value && !planetDetailsLoading.value) {
        loadPlanetDetails()
      }
      break
    case 'ashtakavarga':
      if (!ashtakavargaData.value && !ashtakavargaLoading.value) {
        loadAshtakavarga()
      }
      break
    case 'jaimini':
      if (!jaiminiData.value && !jaiminiLoading.value) {
        loadJaimini()
      }
      break
    case 'shadbala':
      if (!shadbalaData.value && !shadbalaLoading.value) {
        loadShadbala()
      }
      break
    case 'transits':
      if (!transitData.value && !transitLoading.value) {
        loadTransits()
      }
      break
  }
})
</script>
