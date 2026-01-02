<script>
    /**
   * @type {{ completed: any; description: any; }}
   */
     export let task;

     function toggleTask(){
        ///NOT SUREEE
     }

     function deleteTask(){
        //NOT SUREEEE
     }


</script>
  
<ul class:completed={task.completed}>
    <button on:click={() => deleteTask()}>🗑</button>
    {task.description}
    <input
      type="checkbox"
      checked={task.completed}
      on:click={() => toggleTask()}
    />
  </ul>
 