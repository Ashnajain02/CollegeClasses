
import express from 'express'
import cors from 'cors'
const app = express()
app.use(cors())

// const HOST = process.env.HOST || '127.0.0.1';
const PORT = process.env.PORT || 3000;

app.get('/api/air-quality', async (req, res) => {
    try {
      const response = await fetch('http://localhost:4000/aqi');
      const data = await response.json();
      res.json(data);
    } catch (error) {
      res.status(500).json({ error: 'Failed to fetch air quality data from the producer server' });
    }
});

app.get('/display/air-quality', async (req, res) => {
    try {
      const response = await fetch('http://localhost:4000/aqi');
      const data = await response.json();
      res.send(`Air Quality Data: ${data.aqi}`);
    } catch (error) {
      res.status(500).send('Failed to fetch and display air quality data');
    }
});

app.get('/api/humidity', async (req, res) => {
    try {
      const response = await fetch('http://localhost:4000/humidity');
      const data = await response.json();
      res.json(data);
    } catch (error) {
      res.status(500).json({ error: 'Failed to fetch humidity data from the producer server' });
    }
});

app.get('/api/wind', async (req, res) => {
    try {
      const response = await fetch('http://localhost:4000/wind');
      const data = await response.json();
      res.json(data);
    } catch (error) {
      res.status(500).json({ error: 'Failed to fetch wind data from the producer server' });
    }
});

app.get('/api/soil-moisture', async (req, res) => {
    try {
      const response = await fetch('http://localhost:4000/soil-moisture');
      const data = await response.json();
      res.json(data);
    } catch (error) {
      res.status(500).json({ error: 'Failed to fetch soil data from the producer server' });
    }
});

app.get('/api/solar-radiation', async (req, res) => {
    try {
      const response = await fetch('http://localhost:4000/solar-radiation');
      const data = await response.json();
      res.json(data);
    } catch (error) {
      res.status(500).json({ error: 'Failed to fetch soil data from the producer server' });
    }
});

app.get('/api/precipitation', async (req, res) => {
    try {
      const response = await fetch('http://localhost:4000/precipitation');
      const data = await response.json();
      res.json(data);
    } catch (error) {
      res.status(500).json({ error: 'Failed to fetch precipitation data from the producer server' });
    }
});

app.get('/api/uvIndex', async (req, res) => {
    try {
      const response = await fetch('http://localhost:4000/uvIndex');
      const data = await response.json();
      res.json(data);
    } catch (error) {
      res.status(500).json({ error: 'Failed to fetch uvIndex data from the producer server' });
    }
});

app.get('/api/noisePollution', async (req, res) => {
    try {
      const response = await fetch('http://localhost:4000/noisePollution');
      const data = await response.json();
      res.json(data);
    } catch (error) {
      res.status(500).json({ error: 'Failed to fetch noisePollution data from the producer server' });
    }
});


app.listen(PORT, () => {
  console.log(`Server is running on PORT ${PORT}`);
});