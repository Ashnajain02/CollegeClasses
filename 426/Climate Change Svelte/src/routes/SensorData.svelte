<script>
  let aqiData = {}; 
  let humidityData = {};
  let windData = {}; 
  let soilMoistureData = {};
  let solarRadiationData = {};
  let precipitationData = {};
  let uvIndexData = {};
  let noisePollutionData = {}
  import {onMount} from 'svelte';


  let fetchSensor = async function fetchSensorData() {
    try {
      let response = await fetch('http://localhost:3000/api/air-quality');
      aqiData = await response.json();

      response = await fetch('http://localhost:3000/api/humidity');
      humidityData = await response.json();
      
      response = await fetch('http://localhost:3000/api/wind');
      windData = await response.json();

      response = await fetch('http://localhost:3000/api/soil-moisture');
      soilMoistureData = await response.json();

      response = await fetch('http://localhost:3000/api/solar-radiation');
      solarRadiationData = await response.json();

      response = await fetch('http://localhost:3000/api/precipitation');
      precipitationData = await response.json();

      response = await fetch('http://localhost:3000/api/uvIndex');
      uvIndexData = await response.json();

      response = await fetch('http://localhost:3000/api/noisePollution');
      noisePollutionData = await response.json();

    } catch (error) {
      console.error('Failed to fetch sensor data', error);
    }
  } 
  onMount(fetchSensor)
</script>

<div class="sensor-data">
  <h2>Sensor Data</h2>
  <button on:click={fetchSensor}>Fetch Sensor Data</button>

  <ul>
    <li>Air Quality: {aqiData.aqi}</li>
    <li>Humidity: {humidityData.humidity}</li>
    <li>Wind Speed: {windData.windSpeed}</li>
    <li>Wind Direction: {windData.windDirection}</li>
    <li>Soil Moisture: {soilMoistureData.soilMoisture}</li>
    <li>Solar Radiation: {solarRadiationData.solarRadiation}</li>
    <li>Precipitation: {precipitationData.precipitation}</li>
    <li>UV Index: {uvIndexData.uvIndex}</li>
    <li>Noise Pollution: {noisePollutionData.noisePollution}</li>
  </ul>
</div>
