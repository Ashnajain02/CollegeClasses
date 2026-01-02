// Entry Point

import express from 'express'
import morgan from 'morgan'
import helmet from 'helmet'
import cors from 'cors'
import {caesarEncrypt, caesarDecrypt} from './modules/caesar.js'

const app = express()
const port = process.env.port || 3000;

app.use(morgan('dev'))
app.use(helmet())
app.use(cors())
app.use(express.json())

function caesarCipherDecryptMiddleware(req, res, next){
    try{
        let message = req.body["message"]
        let shift = parseInt(req.query["shift"])
        req.body["message"] = caesarDecrypt(message, shift)
        next()
    }
    catch{
        console.log("error")
    } 
}

function caesarCipherEncryptMiddleware(req, res, next){
    try {
        let message = req.body["message"]
        let shift = parseInt(req.query["shift"])
        req.body["message"] = caesarEncrypt(message, shift)
        next()
    }
    catch {
        console.log("error")
    }
}

function sendMessage(req, res, next){
    const currentTime = new Date().toISOString();
    req.body["time"] = `Time and Date: ${currentTime}`;
    res.send(req.body) // May need to be in JSON format
}

app.post('/testEncrypt', caesarCipherEncryptMiddleware)
app.use('/testEncrypt', sendMessage)

// app.post('/testDecrypt', caesarCipherEncryptMiddleware)
// app.use('/testDecrypt', sendMessage)



app.listen(port, () => {
    console.log(`Server is running on port ${port}`);
  });