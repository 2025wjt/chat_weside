<template>
  <div class="min-h-screen flex items-center justify-center">
    <div v-if="mode === 'login'">
      <Login @success="$emit('success')" />
      <p class="text-center mt-4">
        还没有账号？
        <button @click="mode = 'register'" class="text-blue-500">注册</button>
      </p>
    </div>
    <div v-else>
      <Register @success="$emit('success')" />
      <p class="text-center mt-4">
        已有账号？
        <button @click="mode = 'login'" class="text-blue-500">登录</button>
      </p>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import Login from './Login.vue'
import Register from './Register.vue'

const mode = ref('login')
</script>
