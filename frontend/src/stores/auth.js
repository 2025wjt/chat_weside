import { defineStore } from 'pinia'
import { ref } from 'vue'

export const useAuthStore = defineStore('auth', () => {
  const token = ref(localStorage.getItem('token') || null)
  const username = ref(localStorage.getItem('username') || null)
  const userId = ref(localStorage.getItem('userId') || null)

  const setAuth = (newToken, newUsername, newUserId) => {
    token.value = newToken
    username.value = newUsername
    userId.value = newUserId
    localStorage.setItem('token', newToken)
    localStorage.setItem('username', newUsername)
    localStorage.setItem('userId', newUserId)
  }

  const clearAuth = () => {
    token.value = null
    username.value = null
    userId.value = null
    localStorage.removeItem('token')
    localStorage.removeItem('username')
    localStorage.removeItem('userId')
  }

  const isAuthenticated = () => !!token.value

  return {
    token,
    username,
    userId,
    setAuth,
    clearAuth,
    isAuthenticated
  }
})
