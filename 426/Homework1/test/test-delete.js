import {test} from 'node:test'
import assert from 'node:assert/strict'

test("Delete Existing Session", async() => {
    const response = await fetch('http://localhost:3000/api/sessions/1',{
        method: 'DELETE'
    })
    const body = await response.text()
    console.log(body)
    assert.equal(response.status, 200)
    assert.equal(body, "Deleted session")
})

test("Delete Non - Existing Session", async() => {
    const response = await fetch('http://localhost:3000/api/sessions/1001',{
        method: 'DELETE'
    })
    const body = await response.text()
    console.log(body)
    assert.equal(response.status, 200)
    assert.equal(body, "Deleted session")
})