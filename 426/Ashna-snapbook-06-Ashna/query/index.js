import express from 'express';
import cors from 'cors';
import Store from './store.js';

const app = express();

app.use(cors());
app.use(express.json());

app.get('/posts', (req, res) => {
  const posts = Store.read();
  res.send(posts);
});

app.post('/events', (req, res) => {
  const { type, data } = req.body;

  const posts = Store.read();
  if (type === 'PostCreated') {
    const { id, title } = data;
    posts[id] = { id, title, comments: [] };
  }

  if (type === 'CommentCreated') {
    const { id, content, postId } = data;
    console.log(`postId = ${postId}`);
    const post = posts[postId];
    console.log(post);
    post.comments.push({ id, content, postId, status: 'under_review ', vote: 0});
  }

  if (type === 'CommentModerated') {
    const { id, postId, status } = data;
    for (const comment of posts[postId].comments) {
      if (comment.id == id) {
        comment.status = status;
      }
    }
  }

  if (type === 'CommentVoted') {
    const { voteType, id, postId } = data;
    console.log("voteType: ", voteType)
    for (const comment of posts[postId].comments) {
      if (comment.id == id) {
        if (voteType == 'upvote'){
          comment.vote += 1
        }
        else{
          comment.vote -= 1
        }
        console.log("comment.vote, ", comment.vote)
      }
    }
  }


  Store.write(posts);
  //console.log(posts);
  res.send({ status: 'OK' });
});

app.listen(4002, () => {
  console.log('Listening on 4002');
});
