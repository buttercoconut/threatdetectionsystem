<template>
  <div id="app">
    <router-view />
  </div>
</template>

<script setup>
// No script needed for root component
</script>

<style>
/* Global styles */
body {
  margin: 0;
  font-family: Arial, sans-serif;
}

#app {
  display: flex;
  flex-direction: column;
  min-height: 100vh;
}

nav {
  background: #333;
  color: #fff;
  padding: 0.5rem;
}

nav a {
  color: #fff;
  margin-right: 1rem;
  text-decoration: none;
}

nav a.router-link-exact-active {
  font-weight: bold;
}

main {
  flex: 1;
  padding: 1rem;
}
</style>
