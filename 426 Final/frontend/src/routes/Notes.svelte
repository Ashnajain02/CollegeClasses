<script>
    import { onMount } from "svelte";

    let notes = '';
    let isEditing = false;

    async function fetchNotes(){
		const response = await fetch(`http://localhost:4020/notes`);
        const data = await response.json();
        notes = data.notes
	}

    onMount(fetchNotes)
  
    async function saveNotes() {
        const response = await fetch('http://localhost:4020/editNotes', {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({notes})
   		});
        const data = await response.json();
        notes = data.notes
        isEditing = false; 
    }
  
  
    function startEditing() {
      isEditing = true;
    }
  </script>
  
  <style>
    /* Add your CSS styles here */
    textarea {
      width: 100%;
      height: 100px;
      margin-bottom: 10px;
    }
  </style>
  
  <div>
    <h2>Notes</h2>
  
    {#if isEditing}
      <textarea bind:value={notes} placeholder="Type your notes here..."></textarea>
    {:else}
      <!-- <p>{savedNotes}</p> -->
      <p>{notes}</p>
    {/if}
  
    <button on:click={isEditing ? saveNotes : startEditing}>
      {isEditing ? "Save" : "Edit"}
    </button>
  </div>
  