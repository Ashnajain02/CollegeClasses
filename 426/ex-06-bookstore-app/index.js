// Entry Point

import express from 'express'
import errorMiddleWare from './error-mw.js';
import winston from 'winston';

const app = express()
const port = process.env.PORT || 3000;
app.use(express.json())

import { createRequire } from 'module';
const require = createRequire(import.meta.url);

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

let inventory = require("./books.json")[["books"]];

// GET /api/books: Retrieve a list of all books in the inventory.
app.get('/api/books', (req, res) => {
    res.status(200).json({inventory})
    logger.info("A GET request to get the entire inventory");
})

// GET /api/books/:id: Retrieve the details of a specific book by its id.
app.get('/api/books/:id', (req, res) => {
    let {id} = req.params
    console.log(id)
    let book = inventory.filter(x => x.id == id)
    res.status(200).json(book)
    logger.info('A GET request to get info on one specific book');
})

// POST /api/books: Add a new book to the inventory.
app.post('/api/books', (req, res) => {
    const newBook = req.body
    inventory.push(newBook)
    res.status(200).send("Added new Book")
    logger.info('A POST request to add a new book to the inventory');
})

// PUT /api/books/:id: Update the details of a book by its id.
app.put('/api/books/:id', (req, res) => {
    const {id} = req.params
    const newDetails = req.body

    inventory = inventory.map((book) => {
        if (book.id == parseInt(id)) {
            newDetails.id = parseInt(id)
          return newDetails ;
        } else {
          return book;
        }});
    res.status(200).send("Updated Book")
    logger.info('A PUT request to update and existing book');
})

// DELETE /api/books/:id: Remove a book from the inventory by its id.
app.delete('/api/books/:id', (req, res) => {
    const {id} = req.params
    inventory = inventory.filter(x => x.id != parseInt(id))
    res.status(200).send("Deleted Book")
    logger.info('A DELETE request to remove a book from the inventory');
})

app.use(errorMiddleWare);

app.listen(port, () => {
    console.log(`Server is running on port ${port}`);
});

