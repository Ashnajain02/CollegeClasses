import {test} from 'node:test'
import assert from 'node:assert/strict'

test("Adds a Book to Inventory", async() => {
    const response = await fetch('http://localhost:3000/api/books', {
        method: 'POST',
        body: JSON.stringify({
                "id": 5, 
                "title": "New Book Title", 
                "author": "New Book Author", 
                "genre": "New Book Genre", 
                "price": 14, 
                "quantity": 14
        })
    })
    const body = await response.text()

    assert.equal(response.status, 200)
    assert.equal(body, "Added new Book")
})

