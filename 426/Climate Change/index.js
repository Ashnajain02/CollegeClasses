// app.js
import express from 'express';
//const fetch = require('node-fetch');
//import {generateRandomData, updateEnvironmentalData} from './sensor.js'

const app = express();
const port = process.env.PORT || 3000;

export let data;
const generateRandomData = () => {
    data = {
      aqi: Math.floor(Math.random() * 301),
      humidity: (Math.random() * 100).toFixed(2),
      windSpeed: (Math.random() * 30).toFixed(2),
      windDirection: Math.floor(Math.random() * 360),
      soilMoisture: (Math.random() * 100).toFixed(2),
      solarRadiation: (Math.random() * 1000).toFixed(2),
      precipitation: (Math.random() * 100).toFixed(2),
      uvIndex: Math.floor(Math.random() * 12),
      noisePollution: (Math.random() * 100).toFixed(2),
    };
    return data;
};

  const updateEnvironmentalData = () => {
    data = generateRandomData();
  };

data = generateRandomData()

const interval = 5000; 
setInterval(updateEnvironmentalData, interval);

app.get('/aqi', (req, res) => {
    const aqi = data.aqi;
    res.json({ aqi });
})

app.get('/api/air-quality', async (req, res) => {
    try {
      const response = await fetch('http://localhost:3000/aqi');
      const data = await response.json();
      res.json(data);
    } catch (error) {
      res.status(500).json({ error: 'Failed to fetch air quality data from the producer server' });
    }
});

app.get('/display/air-quality', async (req, res) => {
    try {
      const response = await fetch('http://localhost:3000/aqi');
      const data = await response.json();
      res.send(`Air Quality Data: ${data.aqi}`);
    } catch (error) {
      res.status(500).send('Failed to fetch and display air quality data');
    }
});

app.listen(port, () => {
  console.log(`Server is running on port ${port}`);
});