// routes/routes.js
import express from 'express';

const router = express.Router();

// Define a basic route
router.get('/', (req, res) => {
  res.send('Welcome to the Express Router Exercise');
});

// Define another route
router.get('/about', (req, res) => {
  res.send('This is the about page');
});

export default router;