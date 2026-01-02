export class Task {
    constructor(id, description, completed) {
      this.id = id;
      this.description = description;
      this.completed = completed;
    }
  
    getId() {
      return this.id;
    }
  
    getDescription() {
      return this.description;
    }
  
    getCompleted() {
      return this.completed;
    }

    checkBox() {
        this.completed = !this.completed;
    }
  
    static nextItemId = 0;
  
    // @ts-ignore
    static fromJson(json) {
      return new Task(this.nextItemId++, json.description, json.completed);
    }

  }
  
  export class Tasks {
    // @ts-ignore
    constructor(tasks = []) {
      this.tasks = tasks;
    }
  
    getTasks() {
      return this.tasks;
    }

    getNumberIncomplete(){
        return this.tasks.filter((t) => t.completed == false).length
    }

    getNumberComplete(){
        return this.tasks.filter((t) => t.completed == true).length
    }
  
    
    /**
       * @param {any} task
       */
    addTask(task) {
      this.tasks.push(task);
    }
  
    /**
       * @param {{ getId: () => any; }} task
       */
    removeTask(task) {
      this.tasks = this.tasks.filter((i) => i.getId() !== task.getId());
    }
  
  
    static create() {
      return new Tasks();
    }
  
    /**
       * @param {any[]} json
       */
    static fromJson(json) {
      return new Tasks(json.map((i) => Task.fromJson(i)));
    }
  }
  