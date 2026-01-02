<script>
    import LevelTwo from './LevelTwo.svelte';

    let title = "Ashna's ToDo List:"
    let des = ""
    let tasks = [
		{id: '0', description: "wash dishes", completed: false},
		{id: '1', description: "finish 426", completed: false},
		{id: '2', description: "make dinner", completed: true},
		{id: '3', description: "pick up package", completed: false},
		{id: '4', description: "go to office hours", completed: true}
	];

 

</script>

<h1>{title}</h1>
<!-- <input bind:value={des}> -->
<!-- <button class="addTask" on:click={addTask}>Add Task</button> -->
<LevelTwo {tasks}/>