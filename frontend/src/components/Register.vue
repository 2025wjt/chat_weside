<template>
  <div class="max-w-md mx-auto bg-white rounded-lg shadow-md p-6">
    <h2 class="text-2xl font-bold mb-6">注册</h2>
    <form @submit.prevent="handleRegister">
      <div class="mb-4">
        <label class="block text-gray-700 mb-2">用户名</label>
        <input
          v-model="username"
          type="text"
          class="w-full px-3 py-2 border rounded"
          required
        />
      </div>
      <div class="mb-4">
        <label class="block text-gray-700 mb-2">密码</label>
        <input
          v-model="password"
          type="password"
          class="w-full px-3 py-2 border rounded"
          required
        />
      </div>
      <button
        type="submit"
        class="w-full bg-blue-500 text-white py-2 rounded hover:bg-blue-600"
      >
        注册
      </button>
      <p v-if="error" class="text-red-500 mt-4">{{ error }}</p>
    </form>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import axios from 'axios'
import { useAuthStore } from '../stores/auth'

const emit = defineEmits(['success'])
const auth = useAuthStore()

const username = ref('')
const password = ref('')
const error = ref('')

const handleRegister = async () => {
  try {
    const response = await axios.post('http://localhost:8000/api/auth/register', {
      username: username.value,
      password: password.value
    })
    
    auth.setAuth(response.data.access_token, response.data.username, null)
    emit('success')
  } catch (err) {
    error.value = err.response?.data?.detail || '注册失败'
  }
}
</script>
