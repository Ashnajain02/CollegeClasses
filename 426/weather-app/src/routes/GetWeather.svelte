<script>
    import { onMount } from 'svelte';
    import { weatherInfo} from './store.js';
    let latitude = '';
    let longitude = '';

    let city = '';
    let state = '';


    let fetchWeather = async function fetchWeatherData(){
        try{
            let apiURL = 'http://localhost:3000/weather/' + latitude + '/' + longitude
            let response = await fetch(apiURL)
            let data = await response.json()
            // console.log(data)
            weatherInfo.set(data)
            latitude = '';
            longitude = '';
        }
        catch (error) {
            console.log("error: ", error)
        }
    }

    let fetchWeatherCityState = async function fetchWeatherData(){
        try{
            //weather/location/:cityName/:stateName
            let apiURL = 'http://localhost:3000/weather/location/' + city + '/' + state
            let response = await fetch(apiURL)
            let data = await response.json()
            //console.log("fetchWeaatherCityState: ", data)
            weatherInfo.set(data)
            city = '';
            state = '';
        }
        catch (error) {
            console.log("error: ", error)
        }
    }

  </script>

<!-- <div>
    <label for="city">City:</label>
    <input type="text" id="city" bind:value={city} />
  
    <label for="state">State:</label>
    <input type="text" id="state" bind:value={state} />
  
    <button on:click={fetchWeatherCityState}>Get Weather</button>
  </div>
   -->

  <div>
    <label for="latitude">Latitude:</label>
    <input type="text" id="latitude" bind:value={latitude} />
  
    <label for="longitude">Longitude:</label>
    <input type="text" id="longitude" bind:value={longitude} />
  
    <button on:click={fetchWeatherCityState}>Get Weather</button>
  </div>

 