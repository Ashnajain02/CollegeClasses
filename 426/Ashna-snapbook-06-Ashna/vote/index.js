import express from 'express';
import logger from 'morgan';
import cors from 'cors';

const app = express();

app.use(logger('dev'));
app.use(cors());
app.use(express.json());

const PORT = process.env.PORT || 5001;
const eventPort = 4005;

app.post('/vote', async (req, res) => {
    const { voteType, data } = req.body;
    let { id, postId } = data;

    await fetch('http://localhost:4005/events', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Accept': 'application/json'  },
      body: JSON.stringify({
        type: 'CommentVoted',
        data: {
          voteType: voteType,
          id: id,
          postId: postId
        }
      })
    })
});

app.post('/events', async (req, res) => {
  const event = req.body;
  const type = event.type;
  console.log(`(${process.pid}) Votes Service Received Event: ${type}`);
  res.send({});
});

app.listen(PORT, () => {
    console.log(`(${process.pid}) Event Bus Listening on ${PORT}`);
});