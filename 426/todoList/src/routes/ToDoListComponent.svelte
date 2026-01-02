<script>
    import Store from './Store.js';
    import { Task, Tasks } from './Tasks.js';
    import TasksComponent from './TasksComponent.svelte';

    export let title = "🔥 Ashna's Todo List 🔥";
    export let tasks = [];
    let des = " "

    let numIncomplete = 0;
    let numComplete = 0; 

    Store.set(Tasks.fromJson(tasks));

    Store.update((data) => {
        tasks = data;
        return tasks;
    });

    Store.subscribe((_tasks) => {
        numIncomplete = _tasks.getNumberIncomplete();
        tasks = _tasks;
  });

    Store.subscribe((_tasks) => {
        numComplete = _tasks.getNumberComplete();
        tasks = _tasks;
    });

    const addTask = () => {
        Store.update((tasks) => {
            let t = Task.fromJson({description: des, completed: false})
            tasks.addTask(t);
            des = " ";
            return tasks;
        });
    };
</script>

<h1>{title}</h1>
<input bind:value={des}>
<button class="addTask" on:click={addTask}>Add Task</button>
<hr />
<TasksComponent />
<hr />

<p>Number Incomplete: {numIncomplete}</p>
<p>Number Complete: {numComplete}</p>
