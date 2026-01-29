import { ref, onMounted, onUnmounted } from 'vue'
import { useAuthStore } from '../stores/auth'

export function useWebSocket(room = 'general') {
  const auth = useAuthStore()
  const socket = ref(null)
  const messages = ref([])
  const onlineUsers = ref([])
  const isConnected = ref(false)

  const connect = () => {
    const token = auth.token
    if (!token) return

    const ws = new WebSocket(`ws://localhost:8000/api/ws?token=${token}&room=${room}`)

    ws.onopen = () => {
      isConnected.value = true
      console.log('WebSocket connected')
    }

    ws.onmessage = (event) => {
      const data = JSON.parse(event.data)
      
      if (data.type === 'message') {
        messages.value.push(data)
      } else if (data.type === 'user_joined') {
        onlineUsers.value.push(data.username)
      } else if (data.type === 'user_left') {
        onlineUsers.value = onlineUsers.value.filter(u => u !== data.username)
      }
    }

    ws.onclose = () => {
      isConnected.value = false
      console.log('WebSocket disconnected')
    }

    ws.onerror = (error) => {
      console.error('WebSocket error:', error)
    }

    socket.value = ws
  }

  const disconnect = () => {
    if (socket.value) {
      socket.value.close()
      socket.value = null
    }
  }

  const sendMessage = (content) => {
    if (socket.value && isConnected.value) {
      socket.value.send(JSON.stringify({
        type: 'message',
        content: content
      }))
    }
  }

  onMounted(() => {
    connect()
  })

  onUnmounted(() => {
    disconnect()
  })

  return {
    messages,
    onlineUsers,
    isConnected,
    sendMessage
  }
}
