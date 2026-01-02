const fs = require('fs');
let filenames = ['file1.txt', 'file2.txt', 'file3.txt']


for (let i = 0; i < filenames.length; i++) {
    fs.readFile(filenames[i], 'utf8', function(err, data){
        if (err){
            console.log("Could not read file")
        }
        else{
            console.log(filenames[i], data)
        }
    })
  };