// routes/routes.js

import express from 'express';
const router = express.Router();

const apiKey = '79d1f0afeb6417da9d04fba9ee9d30c2'


let latitude = 0
let longitude = 0
let myCity = 'Boston'
let recentLocations = []

function addLocation(location){
  if (recentLocations.includes(location)){
    recentLocations.splice(recentLocations.indexOf(location), 1);
  }
  if (recentLocations.length >= 5){
    recentLocations.pop()
    
  }
  recentLocations.unshift(location)
  //console.log("recentLocations: ", recentLocations)
}


// Return weather for specific lat + long
router.get('/weather/:lat/:long', async (req, res) => {
    const lat = req.params.lat;
    const long = req.params.long;
  
    const apiUrl = `https://api.openweathermap.org/data/2.5/weather?lat=${lat}&lon=${long}&appid=79d1f0afeb6417da9d04fba9ee9d30c2`;

    const response = await fetch(apiUrl);
    const data = await response.json();
    addLocation(data.name)
    res.json(data)
  
  });

//returns weather for a specfic city
router.get('/weather/:city', async (req, res) => {
    const city = req.params.city;
    const apiUrl = `https://api.openweathermap.org/data/2.5/weather?q=${city}&appid=${apiKey}`;
    const response = await fetch(apiUrl);
    const data = await response.json();
    addLocation(city)
    res.json(data)

});

//Stores specific lat + long
router.post('/myLocation', async (req, res) => {
    latitude = req.body['lat']
    longitude = req.body['long']
    res.json(latitude, longitude)
});

//Stores specific city 
router.post('/myWeather/:city', async (req, res) => {
    myCity = req.params.city;
    res.json(myCity)
});

//return weather for stored city
router.get('/myWeather', async (req, res) => {
    const apiUrl = `https://api.openweathermap.org/data/2.5/weather?q=${myCity}&appid=${apiKey}`;
    const response = await fetch(apiUrl);
    const data = await response.json();

    latitude = data["coord"]["lat"]
    longitude = data["coord"]["lon"]
    res.json(data)

});

//return and store coordinates for stored city
router.get('/myWeather/coordinates', async (req, res) => {
    const apiUrl = `https://api.openweathermap.org/data/2.5/weather?q=${myCity}&appid=${apiKey}`;
    const response = await fetch(apiUrl);
    const data = await response.json();

    latitude = data["coord"]["lat"]
    longitude = data["coord"]["lon"]
    res.json({latitude, longitude})

});

//return temp for stored city
router.get('/myWeather/temp', async (req, res) => {
    const apiUrl = `https://api.openweathermap.org/data/2.5/weather?q=${myCity}&appid=${apiKey}`;
    const response = await fetch(apiUrl);
    const data = await response.json();

    let temp = data['main']['temp']
    res.json({myCity, temp})
});

//return humidity for stored city
router.get('/myWeather/humidity', async (req, res) => {
    const apiUrl = `https://api.openweathermap.org/data/2.5/weather?q=${myCity}&appid=${apiKey}`;
    const response = await fetch(apiUrl);
    const data = await response.json();

    let humidity = data['main']['humidity']
    res.json({myCity, humidity})
});

//Geocoding API -> convert city/state to lon+lat -> return weather 
router.get('/weather/location/:cityName/:stateName', async (req, res) => {
  myCity = req.params.cityName;
  let myState = req.params.stateName
  let apiUrl = `http://api.openweathermap.org/geo/1.0/direct?q=${myCity}},${myState},US&limit=1&appid=${apiKey}`
  let response = await fetch(apiUrl);
  let data = await response.json();
  addLocation(myCity)
  //console.log(data)
  let lat = data[0].lat
  let long = data[0].lon

  apiUrl = `https://api.openweathermap.org/data/2.5/weather?lat=${lat}&lon=${long}&appid=79d1f0afeb6417da9d04fba9ee9d30c2`;
  response = await fetch(apiUrl);
  data = await response.json();

  res.json(data)
});

//return recentLocations
router.get('/recentLocations', async (req, res) => {
  res.json(recentLocations)
});



export default router;