// routes/api.js

import express from 'express';
import { random, randomN, randomAuthor, randomMatch } from '../modules/random-quote.js';



const router = express.Router();

router.get('/quote', (req, res) => {
    console.log(req.query)
    let result;
    if (req.query.author){
        result = randomAuthor(req.query.author)
    }
    else if (req.query.quote){
        result = randomMatch(req.query.quote)
    }
    else{
        result = random()
    }
    res.json(result) 
});

router.get('/quote/:n', (req, res) => {
    //retrieve a n random quotes
    const {n} = req.params
    const nNum = parseInt(n)
    const result = randomN(nNum)
    res.json(result)
});


export default router;