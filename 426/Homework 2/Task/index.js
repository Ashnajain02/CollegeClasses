// // Task service: 
// Entry Point

import express from 'express'
import cors from 'cors'
import winston from 'winston'



const app = express()
app.use(cors())
const port = process.env.PORT || 3000;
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

let tasks = require("./tasks.json")[["tasks"]];

function nextID(){
    let lastID = tasks[tasks.length - 1].id
    return lastID + 1
}

// return all the tasks
app.get('/list', (req, res) => {
    res.status(200).send(tasks)
    logger.info("A GET request to get all the tasks");
})

// add new task to the list.
app.post('/add', (req, res) => {
    let id = nextID()
    tasks.push({"id": id, "description": req.body.description, "completed": req.body.completed})
    res.status(200).json(tasks)
    logger.info("A POST request to to add a new task");
});

// remove task from list 
app.delete('/remove/:taskID', (req, res) => {
    let id = req.params.taskID
    tasks = tasks.filter(x => x.id != parseInt(id))
    res.status(200).json(tasks)
    logger.info("A DELETE request to get delete a task");
})

//toggle a task
app.post('/toggle/:taskID', (req, res) => {
    let id = req.params.taskID
    for (let i = 0; i < tasks.length; i++) {
        if (tasks[i].id == parseInt(id)){
            tasks[i].completed = !tasks[i].completed
        }
    }

    res.status(200).json(tasks)
    logger.info("A POST request to change the completed status");
})


app.listen(port, () => {
    console.log(`Server is running on port ${port}`);
});

