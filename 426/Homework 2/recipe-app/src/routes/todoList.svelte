<script>

    let title = "Ashna's ToDo List:"
    let des = ""

</script>


<h1>{title}</h1>
<input bind:value={des}>
<button class="addTask" on:click={addTask}>Add Task</button>