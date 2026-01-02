import { writable } from 'svelte/store';
import { Tasks } from './Tasks.js';

const tasks = writable(Tasks.create());

export default tasks;
