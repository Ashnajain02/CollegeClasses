import {test} from 'node:test'
import assert from 'node:assert/strict'

test("Updates an Existing Session Correctly", async() => {
    const response = await fetch('http://localhost:3000/api/sessions/1', {
        method: 'PUT',
        body: JSON.stringify({
            "id": 1,
            "tutor": "Ashna Jain",
            "email": "ashnajain@umass.edu",
            "tutee": "updated",
            "subject": "updated",
            "topic": "updated",
            "date" : "updated",
            "length": 1,
            "price": 43
          })
})
    const body = await response.text()
    assert.equal(response.status, 200)
    assert.equal(body, "Updated Session")
})

test("Updates an Non - Existing Session Correctly", async() => {
    const response = await fetch('http://localhost:3000/api/sessions/1001', {
        method: 'PUT',
        body: JSON.stringify({
            "id": 1,
            "tutor": "Ashna Jain",
            "email": "ashnajain@umass.edu",
            "tutee": "updated",
            "subject": "updated",
            "topic": "updated",
            "date" : "updated",
            "length": 1,
            "price": 43
          })
})
    const body = await response.text()
    assert.equal(response.status, 200)
    assert.equal(body, "Session does not exist")
})