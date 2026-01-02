// modules/random-quote.js

import quotesFile from './quotes.json' assert { type: "json" };

//random(): { quote: string, author: string }
export function random(){ //return one random quote
    const max = quotesFile.quotes.length
    const randomNum = parseInt(Math.random() * max);
    return quotesFile.quotes[randomNum];
}


//randomN(n: number): [ { quote: string, author: string }, ..., n ]
export function randomN(n){ //returns n random quotes as an array of quote objects
    let result = [];
    for(let i = 0; i < n; i++){
        let randomQuote = random();
        result.push(randomQuote);
    }
    return result;
}

//randomAuthor(author: string): [ { quote: string, author: string }* ]
export function randomAuthor(author){ 
    let result = quotesFile.quotes.filter(x => x.author.toLowerCase().includes(author.toLowerCase()))
    return result;    
}

//randomMatch(match: string): [ { quote: string, author: string }* ]
export function randomMatch(match){
    let result = quotesFile.quotes.filter(x => x.quote.toLowerCase().includes(match.toLowerCase())); 
    return result
}