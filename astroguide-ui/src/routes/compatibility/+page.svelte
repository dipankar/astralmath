<script>
  import { onMount } from 'svelte'
  import * as api from '../../lib/api.js'
  
  let person1 = {
    year: '',
    month: '',
    day: '',
    hour: '',
    minute: '',
    latitude: '',
    longitude: '',
    timezone: 'UTC'
  }
  
  let person2 = {
    year: '',
    month: '',
    day: '',
    hour: '',
    minute: '',
    latitude: '',
    longitude: '',
    timezone: 'UTC'
  }
  
  let compatibilityData = null
  let loading = false
  let error = null
  
  async function calculateCompatibility() {
    loading = true
    error = null
    
    try {
      compatibilityData = await api.calculateCompatibility(
        {
          year: parseInt(person1.year),
          month: parseInt(person1.month),
          day: parseInt(person1.day),
          hour: parseInt(person1.hour) || 0,
          minute: parseInt(person1.minute) || 0,
          latitude: parseFloat(person1.latitude),
          longitude: parseFloat(person1.longitude),
          timezone: person1.timezone
        },
        {
          year: parseInt(person2.year),
          month: parseInt(person2.month),
          day: parseInt(person2.day),
          hour: parseInt(person2.hour) || 0,
          minute: parseInt(person2.minute) || 0,
          latitude: parseFloat(person2.latitude),
          longitude: parseFloat(person2.longitude),
          timezone: person2.timezone
        }
      )
    } catch (err) {
      error = `Error calculating compatibility: ${err.message}`
      console.error('Error:', err)
    } finally {
      loading = false
    }
  }
</script>

<h1>Compatibility Analysis</h1>

<div class="persons">
  <div class="person">
    <h2>Person 1</h2>
    
    <div class="form-group">
      <label for="year1">Year</label>
      <input type="number" id="year1" bind:value={person1.year} required />
    </div>
    
    <div class="form-group">
      <label for="month1">Month</label>
      <input type="number" id="month1" bind:value={person1.month} min="1" max="12" required />
    </div>
    
    <div class="form-group">
      <label for="day1">Day</label>
      <input type="number" id="day1" bind:value={person1.day} min="1" max="31" required />
    </div>
    
    <div class="form-row">
      <div class="form-group">
        <label for="hour1">Hour</label>
        <input type="number" id="hour1" bind:value={person1.hour} min="0" max="23" />
      </div>
      
      <div class="form-group">
        <label for="minute1">Minute</label>
        <input type="number" id="minute1" bind:value={person1.minute} min="0" max="59" />
      </div>
    </div>
    
    <div class="form-row">
      <div class="form-group">
        <label for="latitude1">Latitude</label>
        <input type="number" id="latitude1" bind:value={person1.latitude} step="0.0001" required />
      </div>
      
      <div class="form-group">
        <label for="longitude1">Longitude</label>
        <input type="number" id="longitude1" bind:value={person1.longitude} step="0.0001" required />
      </div>
    </div>
    
    <div class="form-group">
      <label for="timezone1">Timezone</label>
      <select id="timezone1" bind:value={person1.timezone}>
        <option value="UTC">UTC</option>
        <option value="Asia/Kolkata">Asia/Kolkata</option>
        <option value="America/New_York">America/New_York</option>
        <option value="Europe/London">Europe/London</option>
        <option value="Australia/Sydney">Australia/Sydney</option>
      </select>
    </div>
  </div>
  
  <div class="person">
    <h2>Person 2</h2>
    
    <div class="form-group">
      <label for="year2">Year</label>
      <input type="number" id="year2" bind:value={person2.year} required />
    </div>
    
    <div class="form-group">
      <label for="month2">Month</label>
      <input type="number" id="month2" bind:value={person2.month} min="1" max="12" required />
    </div>
    
    <div class="form-group">
      <label for="day2">Day</label>
      <input type="number" id="day2" bind:value={person2.day} min="1" max="31" required />
    </div>
    
    <div class="form-row">
      <div class="form-group">
        <label for="hour2">Hour</label>
        <input type="number" id="hour2" bind:value={person2.hour} min="0" max="23" />
      </div>
      
      <div class="form-group">
        <label for="minute2">Minute</label>
        <input type="number" id="minute2" bind:value={person2.minute} min="0" max="59" />
      </div>
    </div>
    
    <div class="form-row">
      <div class="form-group">
        <label for="latitude2">Latitude</label>
        <input type="number" id="latitude2" bind:value={person2.latitude} step="0.0001" required />
      </div>
      
      <div class="form-group">
        <label for="longitude2">Longitude</label>
        <input type="number" id="longitude2" bind:value={person2.longitude} step="0.0001" required />
      </div>
    </div>
    
    <div class="form-group">
      <label for="timezone2">Timezone</label>
      <select id="timezone2" bind:value={person2.timezone}>
        <option value="UTC">UTC</option>
        <option value="Asia/Kolkata">Asia/Kolkata</option>
        <option value="America/New_York">America/New_York</option>
        <option value="Europe/London">Europe/London</option>
        <option value="Australia/Sydney">Australia/Sydney</option>
      </select>
    </div>
  </div>
</div>

<button on:click={calculateCompatibility} disabled={loading}>
  {loading ? 'Calculating...' : 'Calculate Compatibility'}
</button>

{#if error}
  <div class="error">
    {error}
  </div>
{/if}

{#if compatibilityData}
  <div class="compatibility-results">
    <h2>Compatibility Results</h2>
    
    <div class="score">
      <h3>Compatibility Score</h3>
      <div class="score-value">{compatibilityData.score.toFixed(2)}/100</div>
      <p class="description">{compatibilityData.description}</p>
    </div>
  </div>
{/if}

<style>
  .persons {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
    gap: 2rem;
    margin-bottom: 2rem;
  }
  
  .person {
    background: #f8f9fa;
    padding: 1.5rem;
    border-radius: 8px;
  }
  
  .form-row {
    display: flex;
    gap: 1rem;
  }
  
  .form-row .form-group {
    flex: 1;
  }
  
  .compatibility-results {
    margin-top: 2rem;
    padding: 1rem;
    background: #f8f9fa;
    border-radius: 8px;
    text-align: center;
  }
  
  .score-value {
    font-size: 2rem;
    font-weight: bold;
    color: #007bff;
  }
  
  .description {
    font-size: 1.1rem;
    margin-top: 1rem;
  }
</style>