import express from 'express'
import cors from 'cors'
import winston from 'winston'

const app = express()
const port = process.env.PORT || 4010;

app.use(cors())
app.use(express.json())

const logger = winston.createLogger({
    level: 'info',
    format: winston.format.combine(
      winston.format.timestamp(),
      winston.format.simple()
    ),
    transports: [
      new winston.transports.Console(),
      new winston.transports.File({ filename: 'app.log' })
    ]
});

import { createRequire } from 'module';
const require = createRequire(import.meta.url);

let profile = require("./profile.json")[["profile"]];

//return profile information
app.get('/profile', (req, res) => {
    res.status(200).send(profile)
    logger.info("A GET request to get the profile info");
})

// Edit the profile
app.put('/editProfile', (req, res) => {
    profile = req.body
    res.status(200).json(profile)
    logger.info("A PUT request to get edit the profile info");
});

app.listen(port, () => {
    console.log(`Server is running on port ${port}`);
});




