import express from 'express';
import routes from './routes/routes.js';
import apis from './routes/api.js';

const app = express();
const port = process.env.port || 3000;

// Use the routes defined in routes/routes.js
app.use('/', routes);
app.use('/api', apis);

// Start the server
app.listen(port, () => {
  console.log(`Server is running on http://localhost:${port}`);
});