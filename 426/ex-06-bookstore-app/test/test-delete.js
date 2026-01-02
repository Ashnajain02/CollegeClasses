import {test} from 'node:test'
import assert from 'node:assert/strict'

test("Delete Specific Book", async() => {
    const response = await fetch('http://localhost:3000/api/books/4',{
        method: 'DELETE'
    })
    const body = await response.text()
    console.log(body)
    assert.equal(response.status, 200)
    assert.equal(body, "Deleted Book")
})