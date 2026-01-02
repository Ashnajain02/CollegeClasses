import express from 'express'
import cors from 'cors'
import winston from 'winston'

const app = express()
const port = process.env.PORT || 4020;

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

let notes = require("./notes.json")[["notes"]];

//return notes
app.get('/notes', (req, res) => {
    res.status(200).send(notes)
    logger.info("A GET request to get the notes");
})

// Edit the notes
app.put('/editNotes', (req, res) => {
    notes = req.body
    res.status(200).json(notes)
    logger.info("A PUT request edit a note");
});

app.listen(port, () => {
    console.log(`Server is running on port ${port}`);
});




