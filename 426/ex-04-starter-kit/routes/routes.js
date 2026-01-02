// A place to start adding routes.

import express from 'express';
import fetch from 'node-fetch';

const router = express.Router();

router.get('/hello', (req, res) => {
    res.json({ message: 'hello world' })
});


router.post('/cocktail', async (req, res) => {
    const input = req.body["cocktail-search"]

    const apiUrl = `https://www.thecocktaildb.com/api/json/v1/1/search.php?s=${input}`
    const response = await fetch(apiUrl);
    const data = await response.json();

    if (data.drinks == null){
        res.json(data)
    }
    else if (data.drinks){
        const name = data.drinks.map((x) => x.strDrink);
        res.json({ drinks: name })
    }
})

export default router;

