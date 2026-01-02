<script>
    import { weatherInfo} from './store.js';
    import { onMount } from 'svelte';

    let weatherData;
    weatherInfo.subscribe((val) => {
        weatherData = val;
    });
    
    let locations = [];

    async function fetchLocationData(){
        let apiURL = 'http://localhost:3000/recentLocations'
        let response = await fetch(apiURL)
        let data = await response.json()
        locations = data
        console.log("fetchLocation: ", data)
    }

    //onMount(fetchLocationData)

    weatherInfo.subscribe(fetchLocationData)


</script>

<div>
    <h2>Current Weather</h2>
    <p>City: {weatherData.name}</p>
    <p>Latitude: {weatherData.coord.lat}</p>
    <p>Longitude: {weatherData.coord.lon}</p>
    <p>Temperature: {weatherData.main.temp}</p>
    <p>Humidity: {weatherData.main.humidity}</p>
</div>

<div>
    <h2>Most Recent Locations</h2>
    <ul>
        {#each locations as location}
            <li>{location}</li>
        {/each}
    </ul>
</div>