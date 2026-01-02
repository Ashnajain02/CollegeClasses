import { writable } from 'svelte/store';

let temp = {
    'name': "undefined",
    'coord': {
        'lat': 0,
        'lon': 0
    },
    'main': {
        'temp': 0,
        'humidity':0
    }
};

export const weatherInfo = writable(temp);