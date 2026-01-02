<script>
    import { ProfileStore } from "./store";
    import { onMount } from "svelte";

    let student = {
      name: '',
      rate: '',
      sessionsPerWeek: '',
      subjects: '',
    };

    const allSubjects = ['Math', 'Science', 'History', 'English']
    let isEditing = false;

    async function fetchProfile(){
		const response = await fetch(`http://localhost:4010/profile`);
        const data = await response.json();
        console.log("data:", data, "student: ", student)
        student = data
	}

    onMount(fetchProfile)
  
    async function saveStudent() {
        const response = await fetch('http://localhost:4010/editProfile', {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(student)
   		});
        const data = await response.json();
        console.log('Saved student:', student);
        isEditing = false; 
    }

    function toggleEdit() {
      isEditing = !isEditing;
    }

  </script>
  
  <div>
    <h2>Student Information</h2>
  
    {#if !isEditing}
      <div>
        <p>Name: {student.name}</p>
        <p>Rate: {student.rate}</p>
        <p>Sessions per Week: {student.sessionsPerWeek}</p>
        <p>Subjects: {student.subjects}</p>
        
        <button on:click={toggleEdit}>Edit</button>
      </div>
    {:else}
      <form on:submit|preventDefault={saveStudent}>
        <label>
          Name:
          <input bind:value={student.name} />
        </label>
        <br />
  
        <label>
          Rate:
          <input bind:value={student.rate} />
        </label>
        <br />
  
        <label>
          Sessions per Week:
          <input bind:value={student.sessionsPerWeek} type="number" />
        </label>
        <br />


          <br />

          <label>
            Subjects:
            <select bind:value={student.subjects} multiple>
              {#each allSubjects as subject (subject)}
                <option value={subject}>{subject}</option>
              {/each}
            </select>
          </label>
          <br />
  
  
        <button type="submit">Save</button>
        <button on:click={toggleEdit}>Cancel</button>
      </form>
    {/if}
  </div>
  