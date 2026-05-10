import { createRouter, createWebHistory } from 'vue-router';
import EventDashboard from './components/EventDashboard.vue';
import RuleManagement from './components/RuleManagement.vue';
import AlertDetails from './components/AlertDetails.vue';

const routes = [
  { path: '/', component: EventDashboard },
  { path: '/rules', component: RuleManagement },
  { path: '/alerts', component: AlertDetails },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

export default router;
