<script>
    import ToDoListComponent from './ToDoListComponent.svelte';

    let tasks = [
		{id: '0', description: "wash dishes", completed: false},
		{id: '1', description: "finish 426", completed: false},
		{id: '2', description: "make dinner", completed: true},
		{id: '3', description: "pick up package", completed: false},
		{id: '4', description: "go to office hours", completed: true}
	];
  </script>
  
  <ToDoListComponent {tasks} />

