// Entry Point
import express from 'express';
import morgan from 'morgan';
import helmet from 'helmet';
import routes from './routes/routes.js';

const app = express();
const port = process.env.port || 3000;

app.use(helmet());
app.use(morgan('tiny'));
app.use(express.json())
app.use('/test', routes);

app.listen(port, () => {
    console.log(`Server Started on Port ${port}`);
});