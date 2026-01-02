import { writable } from 'svelte/store';
export const taskInfo = writable([])
export const taskCount = writable({ completed: 0, not_completed: 0 });