import {test} from 'node:test'
import assert from 'node:assert/strict'

test("Returns All Sessions", async() => {
    const response = await fetch('http://localhost:3000/api/sessions')
    const body = await response.text()
    assert.equal(response.status, 200)
})

test("Returns Specific Session", async() => {
    const response = await fetch('http://localhost:3000/api/sessions/1')
    const body = await response.text()
    assert.equal(response.status, 200)
})

test("Returns Total Revenue for Existing Tutor", async() => {
    const response = await fetch('http://localhost:3000/api/totalRevenue?tutor=Ashna Jain')
    const body = await response.text()
    assert.equal(response.status, 200)
    assert.equal(body, '65')
})

test("Returns Total Revenue for Non-Existing Tutor", async() => {
    const response = await fetch('http://localhost:3000/api/totalRevenue?tutor=Kopal Jain')
    const body = await response.text()
    assert.equal(response.status, 200)
    assert.equal(body, '0')
})
