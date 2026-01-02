// // Task service: 4000

import express from 'express'
import cors from 'cors'
import winston from 'winston'

const app = express()
app.use(cors())
const port = process.env.PORT || 4000;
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

//forwards the request to create a task by passing the received JSON object
app.post('/add', async (req, res) => {
    const response = await fetch('http://localhost:3000/add', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(req.body),
    });

    const data = await response.json();
    res.status(200).json(data);
    logger.info("A POST request to add a new tasks");
});

//remove forwards the request to remove a task by 
//passing the received ID to the Task service /remove route.
app.delete('/remove/:taskId', async (req, res) => {
    const taskId = req.params.taskId;
    const response = await fetch(`http://localhost:3000/remove/${taskId}`, {
        method: 'DELETE',
    });
    const data = await response.json();
    res.status(200).json(data);
    logger.info("A DELETE request to delete a specific task");
});

//responds with the entire list of tasks in the in memory database. 
//This route will contact the Task service to get the list of tasks and respond 
//with a status code of 200 if successful or 500 if there was an error.
app.get('/list', async (req, res) => {
    const response = await fetch(`http://localhost:3000/list`);
    const data = await response.json();
    res.status(200).json(data);
    logger.info("A GET request to get all the tasks");
});

// /count: responds with a count of the tasks that are complete and those that are not. 
//This route will request from the Task service the list of tasks and count the number of 
//completed tasks and the number of non-completed tasks and respond with a status code of 200 
//and an object that looks like this: { completed: n, not_completed: m }. 
//If there is an error a 500 status code should be the response.
app.get('/count', async (req, res) => {
    const response = await fetch(`http://localhost:3000/list`);
    const data = await response.json();
    const completed = data.filter(task => task.completed).length;
    const notCompleted = data.length - completed;
    res.status(200).json({ completed: completed, not_completed: notCompleted });
    logger.info("A GET request to count the # of complete/incomplete tasks");
});


app.listen(port, () => {
    console.log(`Server is running on port ${port}`);
});

