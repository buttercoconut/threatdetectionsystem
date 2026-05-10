<template>
  <div class="rule-management">
    <h2>Rule Management</h2>
    <!-- Simple form to add a rule -->
    <form @submit.prevent="addRule">
      <input v-model="newRule.name" placeholder="Rule Name" required />
      <input v-model="newRule.pattern" placeholder="Pattern (regex)" required />
      <input v-model="newRule.severity" placeholder="Severity" required />
      <button type="submit">Add Rule</button>
    </form>
    <ul>
      <li v-for="rule in rules" :key="rule.id">
        {{ rule.name }} - {{ rule.pattern }} - {{ rule.severity }}
      </li>
    </ul>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import axios from 'axios';

const rules = ref([]);
const newRule = ref({ name: '', pattern: '', severity: '' });

const fetchRules = async () => {
  try {
    const response = await axios.get('http://localhost:8000/api/rules');
    rules.value = response.data;
  } catch (err) {
    console.error('Failed to fetch rules', err);
  }
};

const addRule = async () => {
  try {
    await axios.post('http://localhost:8000/api/rules', newRule.value);
    newRule.value = { name: '', pattern: '', severity: '' };
    fetchRules();
  } catch (err) {
    console.error('Failed to add rule', err);
  }
};

onMounted(() => {
  fetchRules();
});
</script>

<style scoped>
.rule-management {
  padding: 1rem;
}

form {
  margin-bottom: 1rem;
}

input {
  margin-right: 0.5rem;
}
</style>
