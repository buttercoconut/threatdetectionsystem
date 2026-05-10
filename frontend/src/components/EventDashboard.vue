<template>
  <div class="event-dashboard">
    <h2>Event Dashboard</h2>
    <table>
      <thead>
        <tr>
          <th>ID</th>
          <th>Timestamp</th>
          <th>Source</th>
          <th>Severity</th>
          <th>Message</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="event in events" :key="event.id">
          <td>{{ event.id }}</td>
          <td>{{ event.timestamp }}</td>
          <td>{{ event.source }}</td>
          <td>{{ event.severity }}</td>
          <td>{{ event.message }}</td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import axios from 'axios';

const events = ref([]);

const fetchEvents = async () => {
  try {
    const response = await axios.get('http://localhost:8000/api/events');
    events.value = response.data;
  } catch (err) {
    console.error('Failed to fetch events', err);
  }
};

onMounted(() => {
  fetchEvents();
});
</script>

<style scoped>
.event-dashboard {
  padding: 1rem;
}

table {
  width: 100%;
  border-collapse: collapse;
}

th, td {
  border: 1px solid #ddd;
  padding: 0.5rem;
}

th {
  background-color: #f5f5f5;
}
</style>
