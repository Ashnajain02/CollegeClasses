<script>
    import Store from './Store.js';
    export let task;

    
    const toggleTask = () => {
        Store.update((tasks) => {
            task.checkBox();
            return tasks;
         });
    };

    const deleteTask = () => {
        Store.update((tasks) => {
            tasks.removeTask(task);
            return tasks;
         });
    };

</script>

<ul class:completed={task.getCompleted()}>
    <button on:click={deleteTask}>🗑</button>
    {task.getDescription()}
    <input
      type="checkbox"
      checked={task.getCompleted()}
      on:click={toggleTask}
    />
</ul>

