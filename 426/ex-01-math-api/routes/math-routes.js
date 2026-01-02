// routes/math-routes.js
import express from 'express';
import add from '../modules/math.js'; 

const router = express.Router();

router.get('/add/:a/:b', (req, res) => {
    //console.log(req.params)
    const { a, b } = req.params;
    const numA = parseInt(a);
    const numB = parseInt(b);
    const sum = add(numA, numB);
    let sumString = sum.toString()
    res.send("The result is: " + sumString)
  });

export default router;