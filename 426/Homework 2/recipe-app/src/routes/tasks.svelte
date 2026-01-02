<script>
    import { Tasks } from './task.js';
    import TaskComponent from './task.svelte';

    let tasks = Tasks.create();

    let numIncomplete = 

</script>

<div class="tasks">
    {#each tasks.getTasks() as t (t.getId())}
      <TaskComponent {t} />
    {/each}
</div>