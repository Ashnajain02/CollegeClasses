import {test} from 'node:test'
import assert from 'node:assert/strict'

test("Updates Exisiting Book", async() => {
    const response = await fetch('http://localhost:3000/api/books/1', {
        method: 'PUT',
        body: JSON.stringify({
            "title": "Updated Book Title", 
            "author": "Updated Book Author", 
            "genre": "Updated Book Genre", 
            "price": 100, 
            "quantity": 100
            
          })
})
    const body = await response.text()

    assert.equal(response.status, 200)
    assert.equal(body, "Updated Book")
})