<script>
    // TODO
        let title = "Ashna's ToDo List"
        let tasks = [
            {id: '0', description: "wash dishes", completed: false},
            {id: '1', description: "finish 426", completed: false},
            {id: '2', description: "make dinner", completed: true},
            {id: '3', description: "pick up package", completed: false},
            {id: '4', description: "go to office hours", completed: true}
        ]
    
        let numIncomplete = tasks.filter(t => t.completed === false).length;
    
        /**
       * @param {number} index
       */
        function toggleTask(index) {
            tasks[index].completed = !tasks[index].completed;
            numIncomplete = tasks.filter(t => !t.completed).length;
          }
    
        const uid = () => String(Date.now().toString(32) + Math.random().toString(16)).replace(/\./g, "");
    
        let des = "";
    
        function addTask(){
            tasks.push({id: uid(), description: des, completed: false})
            tasks = tasks
            numIncomplete += 1
            des = ""
        }
    
        /**
       * @param {number} index
       */
        function deleteTask(index){
            tasks = tasks.filter((t) => t.id !== tasks[index].id)
            numIncomplete = tasks.filter(t => !t.completed).length;
        }
    
    </script>
    
    <h1>{title}</h1>
    <input bind:value= {des}>
    <button class = addTask on:click = {() => addTask()}>Add Task</button>
    <div class= "main">
        <p>Number of Tasks Left: {numIncomplete}</p>
        {#each tasks as t , index}
            <ul class:completed = {t.completed}>
                <button on:click = {() => deleteTask(index)}>🗑</button>
                {t.description}
                <input 
                    type='checkbox' 
                    checked={t.completed}
                    on:click={() => toggleTask(index)} 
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