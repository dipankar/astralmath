<script>
  import { onMount } from 'svelte'
  import * as api from '../../lib/api.js'
  
  let birthData = {
    year: '',
    month: '',
    day: '',
    hour: '',
    minute: '',
    latitude: '',
    longitude: '',
    timezone: 'UTC'
  }
  
  let chartData = null
  let loading = false
  let error = null
  
  async function generateChart() {
    loading = true
    error = null
    
    try {
      chartData = await api.generateChart({
        year: parseInt(birthData.year),
        month: parseInt(birthData.month),
        day: parseInt(birthData.day),
        hour: parseInt(birthData.hour) || 0,
        minute: parseInt(birthData.minute) || 0,
        latitude: parseFloat(birthData.latitude),
        longitude: parseFloat(birthData.longitude),
        timezone: birthData.timezone
      })
    } catch (err) {
      error = `Error generating chart: ${err.message}`
      console.error('Error:', err)
    } finally {
      loading = false
    }
  }
</script>

<h1>Generate Birth Chart</h1>

<form on:submit|preventDefault={generateChart}>
  <div class="form-group">
    <label for="year">Year</label>
    <input type="number" id="year" bind:value={birthData.year} required />
  </div>
  
  <div class="form-group">
    <label for="month">Month</label>
    <input type="number" id="month" bind:value={birthData.month} min="1" max="12" required />
  </div>
  
  <div class="form-group">
    <label for="day">Day</label>
    <input type="number" id="day" bind:value={birthData.day} min="1" max="31" required />
  </div>
  
  <div class="form-row">
    <div class="form-group">
      <label for="hour">Hour</label>
      <input type="number" id="hour" bind:value={birthData.hour} min="0" max="23" />
    </div>
    
    <div class="form-group">
      <label for="minute">Minute</label>
      <input type="number" id="minute" bind:value={birthData.minute} min="0" max="59" />
    </div>
  </div>
  
  <div class="form-row">
    <div class="form-group">
      <label for="latitude">Latitude</label>
      <input type="number" id="latitude" bind:value={birthData.latitude} step="0.0001" required />
    </div>
    
    <div class="form-group">
      <label for="longitude">Longitude</label>
      <input type="number" id="longitude" bind:value={birthData.longitude} step="0.0001" required />
    </div>
  </div>
  
  <div class="form-group">
    <label for="timezone">Timezone</label>
    <select id="timezone" bind:value={birthData.timezone}>
      <option value="UTC">UTC</option>
      <option value="Asia/Kolkata">Asia/Kolkata</option>
      <option value="America/New_York">America/New_York</option>
      <option value="Europe/London">Europe/London</option>
      <option value="Australia/Sydney">Australia/Sydney</option>
    </select>
  </div>
  
  <button type="submit" disabled={loading}>
    {loading ? 'Generating...' : 'Generate Chart'}
  </button>
</form>

{#if error}
  <div class="error">
    {error}
  </div>
{/if}

{#if chartData}
  <div class="chart-results">
    <h2>Chart Results</h2>
    
    <div class="chart-info">
      <h3>Ascendant</h3>
      <p>{chartData.ascendant.toFixed(2)}°</p>
    </div>
    
    <div class="planets">
      <h3>Planetary Positions</h3>
      <table>
        <thead>
          <tr>
            <th>Planet</th>
            <th>Sign</th>
            <th>House</th>
            <th>Nakshatra</th>
          </tr>
        </thead>
        <tbody>
          {#each chartData.planets as planet}
            <tr>
              <td>{planet.name}</td>
              <td>{planet.sign}</td>
              <td>{planet.house}</td>
              <td>{planet.nakshatra}</td>
            </tr>
          {/each}
        </tbody>
      </table>
    </div>
    
    <div class="dashas">
      <h3>Dasha Periods</h3>
      <ul>
        {#each chartData.dashas.slice(0, 5) as dasha}
          <li>{dasha.planet} dasha: {new Date(dasha.start).toLocaleDateString()} to {new Date(dasha.end).toLocaleDateString()}</li>
        {/each}
      </ul>
    </div>
  </div>
{/if}

<style>
  .form-row {
    display: flex;
    gap: 1rem;
  }
  
  .form-row .form-group {
    flex: 1;
  }
  
  .chart-results {
    margin-top: 2rem;
    padding: 1rem;
    background: #f8f9fa;
    border-radius: 8px;
  }
  
  .chart-info {
    margin-bottom: 1rem;
  }
  
  table {
    width: 100%;
    border-collapse: collapse;
    margin-bottom: 1rem;
  }
  
  th, td {
    padding: 0.5rem;
    text-align: left;
    border-bottom: 1px solid #ddd;
  }
  
  th {
    background: #e9ecef;
  }
  
  ul {
    padding-left: 1.5rem;
  }
</style>