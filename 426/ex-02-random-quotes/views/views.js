// views/views.js

//viewHTML(res, quoteData): undefined
export function viewHTML(res, quoteData){
    let myTable = "<table>"
    let tableHeader = "<tr><th scope='col'>Author</th><th scope='col'>Quote</th></tr>"
    myTable += tableHeader
    if (quoteData.length == undefined){
        myTable += "<tr><th>" + quoteData.author + "</th><th>" + quoteData.quote + "</th></tr>"
    }
    else{
        let tableBody = '<tbody>'
        quoteData.forEach(x => {
            tableBody += "<tr><th>" + x.author + "</th><th>" + x.quote + "</th></tr>"
        });
        tableBody += '</tbody>'
        myTable += tableBody
    }

    myTable += "</table>"
    res.setHeader('Content-Type', 'text/html; charset=UTF-8');
    res.write(myTable)
    res.end()
}

// export function viewHTML(res, quoteData){
//     // ADD HEADIND DIPBOBBBBBBB !!! 
//     const myTable = document.createElement("table")
//     const tableBody = document.createElement("tbody");

//     quoteData.map((x) => {
//         const row = document.createElement("tr");

//         const authorCell = document.createElement("td");
//         authorCell.textContent = x.author;

//         const quoteCell = document.createElement("td");
//         quoteCell.textContent = x.quote;

//         row.appendChild(authorCell);
//         row.appendChild(quoteCell);

//         tableBody.appendChild(row);
//     })

//     myTable.appendChild(tableBody)
//     //res.appendChild(myTable)
//     res.send(myTable)
// }
