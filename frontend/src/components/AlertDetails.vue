<template>
  <div class="alert-details">
    <h2>Alert Details</h2>
    <ul>
      <li v-for="alert in alerts" :key="alert.id">
        ID: {{ alert.id }}, Severity: {{ alert.severity }}, Message: {{ alert.message }}
      </li>
    </ul>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import axios from 'axios';

const alerts = ref([]);

const fetchAlerts = async () => {
  try {
    const res = await axios.get('/api/alerts');
    alerts.value = res.data;
  } catch (e) {
    console.error(e);
  }
};

onMounted(fetchAlerts);
</script>

<style scoped>
.alert-details {
  padding: 1rem;
}
</style>
