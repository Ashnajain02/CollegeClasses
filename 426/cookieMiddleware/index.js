// app.js
import express from 'express';
import cookieParser from 'cookie-parser';

const port = process.env.PORT || 3000;
let app = express();

app.use(cookieParser());

app.get('/', function(req, res){
    console.log('Cookies: ', req.cookies);
    res.cookie('name', 'express').send('cookie set'); 
});


app.listen(port, () => {
  console.log(`Server is running on port ${port}`);
});