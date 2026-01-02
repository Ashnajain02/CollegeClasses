<script>
	import { onMount } from 'svelte';
	import {taskCount, taskInfo} from './store.js'

	let title = "Ashna's ToDo List"
	let des = "";
	let numIncomplete = 0;

	async function fetchTasks(){
		const response = await fetch(`http://localhost:4000/list`);
    	const data = await response.json();
		taskInfo.set(data)
	}

	onMount(fetchTasks)

	async function addTask(){
		const response = await fetch('http://localhost:4000/add', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({"description": des, "completed": false}),
   		});
		des = ""
		const data = await response.json();
		taskInfo.set(data)
	}

	async function getNumComplete(){
		const response = await fetch(`http://localhost:4000/count`);
    	const data = await response.json();
		numIncomplete = data.not_completed
	}

	/**
   * @param {number} index
   */
	async function deleteTask(index){
		const response = await fetch(`http://localhost:4000/remove/${index}`, {
			method: 'DELETE',
		});
		const data = await response.json();
		taskInfo.set(data)
	}

	taskInfo.subscribe(getNumComplete)

	/**
   * @param {number} taskId
   */
   async function toggleTask(taskId) {
		const response = await fetch(`http://localhost:3000/toggle/${taskId}`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' }
   		});
    	const data = await response.json();
		taskInfo.set(data)
	}

</script>

<h1>{title}</h1>
<input bind:value= {des}>
<button class = addTask on:click = {() => addTask()}>Add Task</button>

<div class= "main">
	<p>Number of Tasks Left: {numIncomplete}</p>
	{#each $taskInfo as t (t.id)}
		<ul class:completed = {t.completed}>
			<button on:click = {() => deleteTask(t.id)}>🗑</button>
			{t.description}
			<input 
				type='checkbox' 
				checked={t.completed}
				on:click={() => toggleTask(t.id)} 
				>
		</ul>
{/each}
</div>

<style>
/* TODO */
h1{
	color: rgb(237, 124, 223);
}
ul{
	color: rgb(130, 137, 210);
}
.completed{
	text-decoration: line-through; 
	color: gray
}
input {
	width: 200px;
    padding: 5px 10px; /* Adjust padding as needed */
    font-size: 14px; /* Adjust font size as needed */
}
.addTask {
	width: 200px;
    padding: 5px 10px; /* Adjust padding as needed */
    font-size: 14px; /* Adjust font size as needed */
}
</style>