// routes/routes.js

import express from 'express';
import fetch from 'node-fetch';

const router = express.Router();

router.get('/myweather/:lat/:long', async (req, res) => {
    const lat = req.params.lat;
    const long = req.params.long;
  
    const apiUrl = `https://api.openweathermap.org/data/2.5/weather?lat=${lat}&lon=${long}&appid=7a0e1b05bdc853a2d562f70fe388548c`;

    const response = await fetch(apiUrl);
    const data = await response.json();

    console.log(data);
    res.json(data)
  
  });
  
  export default router;