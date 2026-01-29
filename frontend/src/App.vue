<template>
  <div class="min-h-screen bg-gray-100">
    <div class="container mx-auto p-4">
      <h1 class="text-3xl font-bold text-center mb-8">聊天应用</h1>
      <Auth v-if="!auth.isAuthenticated()" @success="handleAuthSuccess" />
      <div v-else>
        <p>欢迎，{{ auth.username }}！</p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { useAuthStore } from './stores/auth'
import Auth from './components/Auth.vue'

const auth = useAuthStore()

const handleAuthSuccess = () => {
  console.log('认证成功')
}
</script>
