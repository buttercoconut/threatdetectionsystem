<template>
  <div class="rule-management">
    <h2>Rule Management</h2>
    <form @submit.prevent="addRule">
      <label>
        Name:
        <input v-model="newRule.name" required />
      </label>
      <label>
        Condition (JSON):
        <textarea v-model="newRule.condition" required></textarea>
      </label>
      <button type="submit">Add Rule</button>
    </form>
    <ul>
      <li v-for="rule in rules" :key="rule.id">
        {{ rule.name }} - {{ rule.condition }}
        <button @click="deleteRule(rule.id)">Delete</button>
      </li>
    </ul>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import axios from 'axios';

const rules = ref([]);
const newRule = ref({ name: '', condition: '{}' });

const fetchRules = async () => {
  try {
    const res = await axios.get('/api/rules');
    rules.value = res.data;
  } catch (e) {
    console.error(e);
  }
};

const addRule = async () => {
  try {
    await axios.post('/api/rules', newRule.value);
    newRule.value = { name: '', condition: '{}' };
    fetchRules();
  } catch (e) {
    console.error(e);
  }
};

const deleteRule = async (id) => {
  try {
    await axios.delete(`/api/rules/${id}`);
    fetchRules();
  } catch (e) {
    console.error(e);
  }
};

onMounted(fetchRules);
</script>

<style scoped>
.rule-management {
  padding: 1rem;
}
form {
  margin-bottom: 1rem;
}
label {
  display: block;
  margin-bottom: 0.5rem;
}
button {
  margin-left: 0.5rem;
}
</style>
