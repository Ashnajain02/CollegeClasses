
<script>
  import ListAppointment from './ListAppointment.svelte';
  import Profile from './Profile.svelte';
  import Notes from './Notes.svelte'

  let currentPage = ListAppointment;

  function navigateTo(page) {
    currentPage = page;
  }
</script>

<style>
  nav {
    display: flex;
    justify-content: space-around;
    padding: 1rem;
    background-color: #3498db;
  }

  nav a {
    color: white;
    text-decoration: none;
    cursor: pointer;
    font-family: palatino, georgia, serif;
    font-size: 140%;
  }
</style>

<main>
  <nav>
    <a on:click={() => navigateTo(ListAppointment)}>Home</a>
    <a on:click={() => navigateTo(Profile)}>Profile</a>
    <a on:click={() => navigateTo(Notes)}>Notes to Instructor</a>
  </nav>

  <svelte:component this={currentPage} />
</main>