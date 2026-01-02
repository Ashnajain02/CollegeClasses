// // Task service: 
// Entry Point

import express from 'express'
import cors from 'cors'
import winston from 'winston'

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

const app = express()
const port = process.env.PORT || 4030;

app.use(cors())
app.use(express.json())


import { createRequire } from 'module';
const require = createRequire(import.meta.url);

let appointments = require("./appointments.json")[["appointments"]];

function nextID(){
    let lastID = 0
    if (appointments.length != 0){
        lastID = appointments[appointments.length - 1].id

    }
    return lastID + 1
}

function calculateAmountDue(rate, duration){
    return rate*duration
}

// return all the appointments
app.get('/appointments', (req, res) => {
    res.status(200).send(appointments)
    logger.info("A GET request to get all the appointments");
})

//Calculate the total amount of money that still needs to be paid 
app.get('/totalDue', (req, res) => {
    let totalDue = appointments.reduce((total, appointment) => total + appointment.AmountDue, 0);
    //console.log(totalDue)
    res.status(200).send(totalDue.toString())
    logger.info("A GET request to get total $ due");
})

// add new appointment to the list.
app.post('/addAppointment', (req, res) => {
    let id = nextID()
    let amountDue = calculateAmountDue(req.body.Rate, req.body.Duration)
    appointments.push({
        "id": id,
        "StudentName": req.body.StudentName, 
        "Duration": req.body.Duration, 
        "Subject": req.body.Subject, 
        "Date": req.body.Date,
        "AmountDue": amountDue,
        "Paid": req.body.Paid
    })
    res.status(200).json(appointments)
    logger.info("A POST request to add a new appointment");
});

// change the paid status of a particular appointment.
app.put('/pay/:id', (req, res) => {
    let id = req.params.id
    let appointment = appointments.filter(x => x.id == parseInt(id))
    appointment[0].Paid = true
    appointment[0].AmountDue = 0
    res.status(200).json(appointments)
    logger.info("A PUT request to change the paid status of a particular appointment");
});

// remove task from list 
app.delete('/remove/:id', (req, res) => {
    let id = req.params.id
    appointments = appointments.filter(x => x.id != parseInt(id))
    res.status(200).json(appointments)
    logger.info("A DELETE request to get delete an appointment");
})


app.listen(port, () => {
    console.log(`Server is running on port ${port}`);
});




