import { createRouter, createWebHistory } from 'vue-router';
import EventDashboard from '@/components/EventDashboard.vue';
import RuleManagement from '@/components/RuleManagement.vue';
import AlertDetails from '@/components/AlertDetails.vue';

const routes = [
  { path: '/', name: 'Home', component: EventDashboard },
  { path: '/rules', name: 'Rules', component: RuleManagement },
  { path: '/alerts', name: 'Alerts', component: AlertDetails },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

export default router;
