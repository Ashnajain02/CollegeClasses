import {test} from 'node:test'
import assert from 'node:assert/strict'

test("Returns Entire Inventory", async() => {
    const response = await fetch('http://localhost:3000/api/books')
    const body = await response.text()

    assert.equal(response.status, 200)
    assert.equal(body, '{"inventory":[{"id":1,"title":"Book 1","author":"Book 1 Author","genre":"Fiction","price":10,"quantity":10},{"id":2,"title":"Book 2","author":"Book 2 Author","genre":"Non-Fiction","price":11,"quantity":11},{"id":3,"title":"Book 3","author":"Book 3 Author","genre":"Fantasy","price":12,"quantity":12},{"id":4,"title":"Book 4","author":"Book 4 Author","genre":"Fantasy","price":13,"quantity":13}]}')
})

test("Returns Specific Book", async() => {
    const response = await fetch('http://localhost:3000/api/books/1')
    const body = await response.text()
    console.log(body)
    assert.equal(response.status, 200)
    assert.equal(body, '[{"id":1,"title":"Book 1","author":"Book 1 Author","genre":"Fiction","price":10,"quantity":10}]')
})