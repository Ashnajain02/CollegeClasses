// app.js
import express from 'express';
import router from './routes/routes.js';
import mathRouter from './routes/math-routes.js'

const app = express();
const port = process.env.PORT || 3000;

// Add your routes here
// -- We will get to this later

// Use the Router for specific routes
app.use('/', router);
app.use('/math', mathRouter)

app.listen(port, () => {
  console.log(`Server is running on port ${port}`);
});

