import { defineStore } from 'pinia'
import { ref } from 'vue'
import axios from 'axios'

export const useChatStore = defineStore('chat', () => {
  const messages = ref([])
  const currentRoom = ref('general')

  const loadHistory = async (room) => {
    try {
      const response = await axios.get(`http://localhost:8000/api/messages/history?room=${room}`)
      messages.value = response.data
    } catch (error) {
      console.error('Failed to load messages:', error)
    }
  }

  return {
    messages,
    currentRoom,
    loadHistory
  }
})
