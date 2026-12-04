/**
 * Vue Router configuration for TaskFlow.
 *
 * Maps URL paths to page views in `src/views/` and updates the browser tab title.
 */

import { createRouter, createWebHistory } from 'vue-router';

import CreateTaskView from '@/views/CreateTaskView.vue';
import DashboardView from '@/views/DashboardView.vue';
import EditTaskView from '@/views/EditTaskView.vue';
import NotFoundView from '@/views/NotFoundView.vue';
import TaskDetailView from '@/views/TaskDetailView.vue';
import TaskListView from '@/views/TaskListView.vue';

const routes = [
  {
    path: '/',
    name: 'dashboard',
    component: DashboardView,
    meta: { title: 'Dashboard – TaskFlow' },
  },
  {
    path: '/tasks',
    name: 'tasks',
    component: TaskListView,
    meta: { title: 'All Tasks – TaskFlow' },
  },
  {
    path: '/tasks/new',
    name: 'task-create',
    component: CreateTaskView,
    meta: { title: 'New Task – TaskFlow' },
  },
  {
    path: '/tasks/:id',
    name: 'task-detail',
    component: TaskDetailView,
    props: true,
    meta: { title: 'Task Details – TaskFlow' },
  },
  {
    path: '/tasks/:id/edit',
    name: 'task-edit',
    component: EditTaskView,
    props: true,
    meta: { title: 'Edit Task – TaskFlow' },
  },
  {
    path: '/:pathMatch(.*)*',
    name: 'not-found',
    component: NotFoundView,
    meta: { title: 'Page Not Found – TaskFlow' },
  },
];

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes,
  scrollBehavior() {
    return { top: 0 };
  },
});

router.afterEach((to) => {
  if (to.meta?.title) {
    document.title = to.meta.title;
  }
});

export default router;
