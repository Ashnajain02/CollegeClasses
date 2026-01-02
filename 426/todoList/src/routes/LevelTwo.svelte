<script>
    import LevelOne from './LevelOne.svelte';
	
    export let tasks;
    console.log(tasks)
</script>

<div class="tasks">

	{#each tasks as t}
		<LevelOne {t} />
	{/each}
</div>