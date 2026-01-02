import {test} from 'node:test'
import assert from 'node:assert/strict'

test("Adds a Session Correctly", async() => {
    const response = await fetch('http://localhost:3000/api/sessions/', {
        method: 'POST',
        body: JSON.stringify({
            "id": 300,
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
    assert.equal(body, "Added a new session")
})

test("Does not add a Session if id exists", async() => {
    const response = await fetch('http://localhost:3000/api/sessions/', {
        method: 'POST',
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
    assert.equal(body, "Session already exists")
})




