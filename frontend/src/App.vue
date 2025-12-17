<template>
  <div class="app">
    <h1>曈曈，你好！</h1>
    <p>{{ message }}</p>
    <button @click="fetchData">曈曈的好朋友</button>
    <div v-if="data.length">
      <h3>后段数据：</h3>
      <ul>
        <li v-for="item in data" :key="item">{{ item }}</li>
      </ul>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'

const message = ref('干妈爱曈曈，曈曈爱干妈')
const data = ref([])

const fetchData = async () => {
  try {
    const response = await fetch('http://localhost:8000/api/data')
    const result = await response.json()
    data.value = result.data
  } catch (error) {
    console.error('获取数据失败:', error)
  }
}
</script>

<style>
.app {
  text-align: center;
  padding: 2rem;
  font-family: Arial, sans-serif;
}

button {
  margin: 1rem;
  padding: 0.5rem 1rem;
  font-size: 1rem;
  cursor: pointer;
}
</style>