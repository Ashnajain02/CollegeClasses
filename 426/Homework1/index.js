// app.js
import express from 'express';
import morgan from 'morgan';
import winston from 'winston';
import helmet from 'helmet';
import dayjs from 'dayjs';
import validator from 'validator';
import {addProcessingFee, calculateTotal} from './calculateMoney.js'


const app = express();
const port = process.env.PORT || 3000;

app.use(express.json())

import { createRequire } from 'module';
const require = createRequire(import.meta.url);

app.use(helmet());
app.use(morgan('tiny'));

// Create a logger instance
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

let sessions = require("./sessions.json")[["sessions"]];

function processingFeeMiddleware(req, res, next){
  try {
      console.log("moneyMiddleware")
      req.body = addProcessingFee(req.body)
      next()
  }
  catch {
      console.log("error")
  }
}

function doesIDExist(sessions, id){
  return sessions.reduce((acc, s) => {
    if (s.id === id){
      acc = true; 
    }
    return acc;
  }, false)
}
// GET /api/sessions: Retrieve a list of all sessions.
app.get('/api/sessions', (req, res) => {
  res.status(200).json(sessions)
  logger.info("A GET request to get all the sessions");
})

// GET /api/sessions/:id: Retrieve the details of a specific session by its id.
app.get('/api/sessions/:id', (req, res) => {
  let {id} = req.params
  let session = sessions.filter(x => x.id == id)
  res.status(200).json(session)
  logger.info('A GET request to get info on one specific session');
})

// GET /api/totalRevenue: Retrieve the total revenue for a specific tutor
app.get('/api/totalRevenue', (req, res) => {
  let tutor = req.query.tutor
  console.log("tutor: ", tutor)
  let total = calculateTotal(tutor, sessions)
  console.log("total: ", total)
  res.status(200).json(total)
  logger.info('A GET request to the total revenue a tutor has made so far');
})

app.post('/api/sessions', processingFeeMiddleware)

// POST /api/sessions: Add a new session 
app.post('/api/sessions', (req, res) => {
  const newSession = req.body
  if (doesIDExist(sessions, newSession.id)){
    res.status(200).send("Session already exists")
  } 
  else{
    newSession.date = dayjs()
    console.log("isEmail: ", validator.isEmail(newSession.email))
    sessions.push(newSession)
    res.status(200).send("Added a new session")
  }
  logger.info('A POST request to add a new session');
})

// PUT /api/sessions/:id: Edit an exiting information
app.put('/api/sessions/:id', (req, res) => {
  const {id} = req.params
  const newDetails = req.body
  let found = false
  sessions = sessions.map((session) => {
    if (session.id == parseInt(id)) {
        newDetails.id = parseInt(id)
        found = true
        return newDetails;
    } else {
      return session;
    }});
    if (found){
      res.status(200).send("Updated Session")
    }
    else{
      res.status(200).send("Session does not exist")
    }
  logger.info('A PUT request to update an existing session');
})

// DELETE /api/sessions/:id: Remove a session by its id.
app.delete('/api/sessions/:id', (req, res) => {
  const {id} = req.params
  let lengthSession = sessions.length
  sessions = sessions.filter(x => x.id != parseInt(id))
  if (sessions.length < lengthSession){
    res.status(200).send("Deleted session")
  }
  else{
    res.status(200).send("Session does not exist")
  }
  logger.info('A DELETE request to remove an existing session');
})

app.listen(port, () => {
  console.log(`Server is running on port ${port}`);
});

