// //listen for CommentsCreated events

import express from 'express';

const app = express();
app.use(express.json());

const PORT = process.env.PORT || 5000;

const restrictedWords = ["apple", "orange", "pear"]

function isCommentValid(inputString) {
    const lowerCaseInput = inputString.toLowerCase();
    for (const word of restrictedWords) {
        if (lowerCaseInput.includes(word.toLowerCase())) {
            return 'REJECTED';
        }
    }
    return 'ACCEPTED';
}


app.post('/events', async (req, res) => {
    const event = req.body
    //check if event is CommentCreated
    if(event.type == "CommentCreated"){
        //made a fetch to the /moderate endpoint
        const { type, data } = req.body;
        const { id, content, postId } = data;
        let flag = isCommentValid(content)

        console.log("flag: ", flag)

        await fetch('http://localhost:4005/events', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Accept': 'application/json'
        },
        body: JSON.stringify({
          type: 'CommentModerated',
          data: {
            id: id,
            content: content,
            postId: postId,
            status: flag
          },
        }),
      });
      res.status(201).send({});
    }
});

app.listen(PORT, () => {
    console.log(`(${process.pid}) Moderator Listening on ${PORT}`);
});