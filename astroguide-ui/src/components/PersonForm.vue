<template>
  <form @submit.prevent class="space-y-4">
    <!-- Date Fields -->
    <div class="grid grid-cols-3 gap-3">
      <div>
        <label class="label">
          <span>Year</span>
          <input
            :value="modelValue.year"
            @input="updateField('year', $event.target.value)"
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
            :value="modelValue.month"
            @input="updateField('month', $event.target.value)"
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
            :value="modelValue.day"
            @input="updateField('day', $event.target.value)"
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
            :value="modelValue.hour"
            @input="updateField('hour', $event.target.value)"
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
            :value="modelValue.minute"
            @input="updateField('minute', $event.target.value)"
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
          :value="modelValue.latitude"
          @input="updateField('latitude', $event.target.value)"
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
          :value="modelValue.longitude"
          @input="updateField('longitude', $event.target.value)"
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
        <select
          :value="modelValue.timezone"
          @change="updateField('timezone', $event.target.value)"
          required
          class="select"
        >
          <option value="">Select timezone...</option>
          <option v-for="tz in commonTimezones" :key="tz.value" :value="tz.value">
            {{ tz.label }}
          </option>
        </select>
      </label>
    </div>

    <!-- Quick Actions -->
    <div class="flex flex-wrap gap-2">
      <button
        type="button"
        @click="fillSampleData"
        class="btn btn-sm variant-ghost-secondary"
      >
        Sample {{ personNumber === 1 ? 'Person' : 'Partner' }}
      </button>
      <button
        type="button"
        @click="useCurrentLocation"
        class="btn btn-sm variant-ghost-tertiary"
      >
        Current Location
      </button>
    </div>
  </form>
</template>

<script setup>
import { useNotifications } from '@/composables/useNotifications'

const props = defineProps({
  modelValue: {
    type: Object,
    required: true
  },
  personNumber: {
    type: Number,
    default: 1
  }
})

const emit = defineEmits(['update:modelValue'])

const { success, error } = useNotifications()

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

// Methods
const updateField = (field, value) => {
  const numericFields = ['year', 'month', 'day', 'hour', 'minute', 'latitude', 'longitude']
  const processedValue = numericFields.includes(field) ? Number(value) : value

  emit('update:modelValue', {
    ...props.modelValue,
    [field]: processedValue
  })
}

const fillSampleData = () => {
  const sampleData = props.personNumber === 1
    ? {
        year: 1990,
        month: 5,
        day: 15,
        hour: 14,
        minute: 30,
        latitude: 28.6139,
        longitude: 77.2090,
        timezone: 'Asia/Kolkata'
      }
    : {
        year: 1988,
        month: 8,
        day: 22,
        hour: 9,
        minute: 45,
        latitude: 19.0760,
        longitude: 72.8777,
        timezone: 'Asia/Kolkata'
      }

  emit('update:modelValue', sampleData)
}

const useCurrentLocation = () => {
  if ('geolocation' in navigator) {
    navigator.geolocation.getCurrentPosition(
      (position) => {
        emit('update:modelValue', {
          ...props.modelValue,
          latitude: position.coords.latitude,
          longitude: position.coords.longitude
        })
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
</script>