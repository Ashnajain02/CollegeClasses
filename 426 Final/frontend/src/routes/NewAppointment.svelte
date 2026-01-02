<script>
  import { onMount } from 'svelte';
  import {AppointmentsStore, ProfileStore} from './store.js'
  //import student from './Profile.svelte';

  let studentName = '';
  let rate = 30; //pass in this as a prop to this file and profile file..

  let duration = '';
  let subject = '';
  let selectedDate = null;

  export let subjects = ['Math', 'English']; 

  async function addAppointment(){
		const response = await fetch('http://localhost:4030/addAppointment', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ 
        "StudentName": studentName, 
        "Duration": duration, 
        "Subject": subject, 
        "Date": selectedDate,
        "Rate": rate,
        "Paid": false})
   		});
      studentName = '';
      duration = '';
      subject = '';
      selectedDate = null;
		  const data = await response.json();
      console.log(data)
		  AppointmentsStore.set(data)
	}

</script>

<style>
  main {
    max-width: 800px;
    margin: 0 auto;
    padding: 20px;
    background-color: #f4f4f4;
    border-radius: 10px;
    box-shadow: 0 0 10px rgba(0, 0, 0, 0.1);
  }

  h1 {
    color: #333;
  }


  label {
    margin-top: 10px;
    font-weight: bold;
  }

  input,
  select {
    margin-top: 5px;
    padding: 5px;
    border: 1px solid #ccc;
    border-radius: 5px;
  }

  button {
    margin-top: 15px;
    padding: 10px;
    background-color: #4caf50;
    color: #fff;
    border: none;
    border-radius: 5px;
    cursor: pointer;
  }

  button:hover {
    background-color: #45a049;
  }
</style>

<main>
  <h1>Book a New Appointment</h1>

  <form on:submit|preventDefault={addAppointment}>
    <label for="studentName">Your Name:</label>
    <input type="text" id="studentName" bind:value={studentName} required />

    <label for="duration">Duration:</label>
    <select id="duration" bind:value={duration} required>
      <option value="0.5">0.5 hour</option>
      <option value="1">1 hour</option>
      <option value="1.5">1.5 hour</option>
      <option value="2">2 hours</option>
    </select>

    <label for="subject">Subject:</label>
    <select id="subject" bind:value={subject} required>
      {#each subjects as subj (subj)}
        <option value={subj}>{subj}</option>
      {/each}
    </select>

    <label for="date">Date:</label>
    <input type="date" id="date" bind:value={selectedDate} required />

    <button type="submit">Submit</button>

  </form>
</main>