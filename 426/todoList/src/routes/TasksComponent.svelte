<script>
	import { Tasks } from './Tasks.js';
	import Store from './Store.js';
	import TaskComponent from './TaskComponent.svelte';

	let tasks = Tasks.create();
	
	Store.subscribe((_tasks) => {
    	tasks = _tasks;
  	});

</script>
<div class="tasks">
	{#each tasks.getTasks() as task (task.getId())}
		<TaskComponent {task} />
	{/each}
</div>
