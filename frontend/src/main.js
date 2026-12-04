/**
 * Vue application entry point.
 *
 * Imports Bootstrap 5 CSS/Icons, custom styles, Pinia, and Vue Router,
 * then mounts the root `App.vue` component into `#app` in `index.html`.
 */

import 'bootstrap/dist/css/bootstrap.min.css';
import 'bootstrap-icons/font/bootstrap-icons.css';
import './assets/styles/main.css';

import { createPinia } from 'pinia';
import { createApp } from 'vue';

import App from './App.vue';
import router from './router';

const app = createApp(App);

app.use(createPinia());
app.use(router);

app.mount('#app');
