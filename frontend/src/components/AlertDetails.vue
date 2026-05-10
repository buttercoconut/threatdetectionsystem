<template>
  <div class="alert-details">
    <h2>Alert Details</h2>
    <ul>
      <li v-for="alert in alerts" :key="alert.id">
        {{ alert.id }} - {{ alert.severity }} - {{ alert.message }}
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
    const response = await axios.get('http://localhost:8000/api/alerts');
    alerts.value = response.data;
  } catch (err) {
    console.error('Failed to fetch alerts', err);
  }
};

onMounted(() => {
  fetchAlerts();
});
</script>

<style scoped>
.alert-details {
  padding: 1rem;
}

ul {
  list-style: none;
  padding: 0;
}

li {
  margin-bottom: 0.5rem;
}
</style>
