
import express from 'express'
import cors from 'cors'
import http from 'http'
const app = express()

app.use(cors())

// const HOST = process.env.HOST || '127.0.0.1';
const PORT = process.env.PORT || 4000;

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

app.get('/humidity', (req, res) => {
  const humidity = data.humidity;
  res.json({ humidity });
})

app.get('/wind', (req, res) => {
  const windSpeed = data.windSpeed;
  const windDirection = data.windDirection;
  res.json({ windSpeed, windDirection });
})

app.get('/soil-moisture', (req, res) => {
  const soilMoisture = data.soilMoisture;
  res.json({ soilMoisture });
})

app.get('/solar-radiation', (req, res) => {
  const solarRadiation = data.solarRadiation;
  res.json({ solarRadiation });
})

app.get('/precipitation', (req, res) => {
  const precipitation = data.precipitation;
  res.json({ precipitation });
})

app.get('/uvIndex', (req, res) => {
  const uvIndex = data.uvIndex;
  res.json({ uvIndex });
})

app.get('/noisePollution', (req, res) => {
  const noisePollution = data.noisePollution;
  res.json({ noisePollution });
})

app.listen(PORT, () => {
    console.log(`Server is running on PORT ${PORT}`);
});
