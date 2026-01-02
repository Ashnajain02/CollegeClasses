import express from 'express';
// import logger from 'morgan';
// import cors from 'cors'

const app = express();

// app.use(logger('dev'));
// app.use(express.json());
// app.use(cors())

//moderatorPort = 5000
//votePort = 5009

// const servicePorts = [3000, 3001, 3002];

// app.post('/events', async (req, res) => {
//   const event = req.body;

//   console.log(`(${process.pid}) Event Bus (Received Event) ${event.type}`);

//   for (const port of servicePorts) {
//     try {
//       console.log(
//         `(${process.pid}) Event Bus (Sending Event to ${port}) ${event.type}`
//       );

//       await fetch(`http://localhost:${port}/events`, {
//         method: 'POST',
//         body: JSON.stringify(event),
//         headers: { 'Content-Type': 'application/json' },
//       });
//     } catch (err) {
//       console.log(err);
//     }
//   }

//   res.send({ status: 'OK' });
// });

app.listen(8000, () => {
  console.log(`(${process.pid}) Event Bus Listening on 3003`);
});
