<!-- AppointmentList.svelte -->

<script>
    import { onMount } from 'svelte';
    import {AppointmentsStore} from './store.js'
    import NewAppointment from './NewAppointment.svelte';

    let zoomLink = 'https://umass-amherst.zoom.us/j/6275000663'

    function openZoomMeeting() {
        window.location.href = zoomLink;
    }

    async function fetchAppointments(){
		const response = await fetch(`http://localhost:4030/appointments`);
        const data = await response.json();
        console.log(data)
        AppointmentsStore.set(data)
	  }

    onMount(fetchAppointments)

    async function payTutor(id){
        const response = await fetch(`http://localhost:4030/pay/${id}`, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' }
   		});
        const data = await response.json();
        AppointmentsStore.set(data)
	  }

    let totalDue = null;

    async function getTotalDue(){
      const response = await fetch(`http://localhost:4030/totalDue`);
      const data = await response.json();
      totalDue = data
    }

    onMount(getTotalDue)
    AppointmentsStore.subscribe(getTotalDue)

    async function removeAppointment(id){
        const response = await fetch(`http://localhost:4030/remove/${id}`, {
        method: 'DELETE',
        headers: { 'Content-Type': 'application/json' }
   		});
        const data = await response.json();
        AppointmentsStore.set(data)
    }

    let mySubjects = ['Algebra 1', 'Algebra 2', 'Geometry', 'Pre-Calc', 'Calc AB'];

</script>
  
<style>
  .card {
    border: 10px solid #ccc;
    padding: 15px;
    margin: 10px;
    border-radius: 8px;
    box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
  }
  .payment{
    text-align: center;
  }
</style>
  
<div>
  <NewAppointment subjects={mySubjects}/>
  <h2 class = 'payment'>Remaining Payment: ${totalDue}</h2>
  <h2>Appointment List</h2>
  {#each $AppointmentsStore as appointment (appointment.id)}
    <div class="card" style="background-color: {!appointment.Paid ? '#ffcccc' : '#ccffcc'};">
      <p>Student Name: {appointment.StudentName}</p>
      <p>Date: {appointment.Date}</p>
      <p>Duration: {appointment.Duration} hour</p>
      <p>Subject: {appointment.Subject}</p>
      <p>Amount Due: ${appointment.AmountDue}</p>
      <p>Paid: {appointment.Paid}</p>
      
      <button on:click={openZoomMeeting} class="zoom-button">Join Zoom Meeting</button>
      {#if !appointment.Paid}
        <button on:click={() => payTutor(appointment.id)}>Pay</button>
      {/if}
      <button on:click={() => removeAppointment(appointment.id)}>Remove</button>
    </div>
  {/each}
</div>
  