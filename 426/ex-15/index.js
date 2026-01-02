import express from "express";
import routes from './routes/routes.js';
import cors from 'cors'

const app = express();
const port = process.env.port || 3000;

app.use(cors())

// Use the routes defined in routes/routes.js
app.use('/', routes);


// Start the server
app.listen(port, () => {
  console.log(`Server is running on http://localhost:${port}`);
});
