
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

    static fromJson(json) {
      return new Task(this.nextItemId++, json.description, json.completed);
    }

}
  
export class Tasks {
    constructor(tasks = []) {
        this.tasks = tasks;
    }

    getTasks() {
        return this.tasks;
    }

    getNumberIncomplete(){
        return this.tasks.filter(t => t.completed === false).length;
    }

    getNumberComplete(){
        return this.tasks.filter(t => t.completed === true).length;
    }

    addTask(task) {
        this.tasks.push(task);
    }

    removeTask(task) {
        this.tasks = this.tasks.filter((t) => t.getId() !== task.getId());
    }

    static create() {
        return new Tasks();
    }

    static fromJson(json) {
        return new Tasks(json.map((i) => Task.fromJson(i)));
    }
}
  