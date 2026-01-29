<template>
  <div class="min-h-screen bg-gray-100">
    <div class="container mx-auto p-4">
      <h1 class="text-3xl font-bold text-center mb-8">聊天应用</h1>
      <Auth v-if="!auth.isAuthenticated()" @success="handleAuthSuccess" />
      <div v-else>
        <div class="flex justify-between items-center mb-4">
          <p class="text-xl">欢迎，{{ auth.username }}！</p>
          <button @click="handleLogout" class="bg-red-500 text-white px-4 py-2 rounded">
            退出
          </button>
        </div>
        <ChatRoom room="general" />
      </div>
    </div>
  </div>
</template>

<script setup>
import { useAuthStore } from './stores/auth'
import Auth from './components/Auth.vue'
import ChatRoom from './components/ChatRoom.vue'

const auth = useAuthStore()

const handleAuthSuccess = () => {
  console.log('认证成功')
}

const handleLogout = () => {
  auth.clearAuth()
}
</script>
