<template>
  <div class="bg-white rounded-lg shadow-md">
    <div class="flex h-[600px]">
      <div class="flex-1 flex flex-col">
        <div class="border-b p-4">
          <h3 class="font-bold">{{ currentRoom }}</h3>
        </div>
        
        <div ref="messagesContainer" class="flex-1 overflow-y-auto p-4">
          <div
            v-for="message in messages"
            :key="message.id"
            class="mb-4"
          >
            <div class="flex items-baseline gap-2 mb-1">
              <span class="font-semibold">{{ message.username }}</span>
              <span class="text-xs text-gray-500">{{ formatTime(message.timestamp) }}</span>
            </div>
            <div class="bg-gray-100 rounded p-2">{{ message.content }}</div>
          </div>
        </div>
        
        <div class="border-t p-4">
          <form @submit.prevent="handleSendMessage">
            <div class="flex gap-2">
              <input
                v-model="newMessage"
                type="text"
                class="flex-1 px-3 py-2 border rounded"
                placeholder="输入消息..."
              />
              <button
                type="submit"
                class="bg-blue-500 text-white px-4 py-2 rounded hover:bg-blue-600"
              >
                发送
              </button>
            </div>
          </form>
        </div>
      </div>
      
      <div class="w-48 border-l p-4">
        <h4 class="font-bold mb-4">在线用户 ({{ onlineUsers.length }})</h4>
        <ul>
          <li v-for="user in onlineUsers" :key="user" class="mb-2">
            {{ user }}
          </li>
        </ul>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, watch, nextTick, onMounted } from 'vue'
import { useWebSocket } from '../composables/useWebSocket'
import { useChatStore } from '../stores/chat'
import { useAuthStore } from '../stores/auth'

const props = defineProps({
  room: {
    type: String,
    default: 'general'
  }
})

const auth = useAuthStore()
const chat = useChatStore()

const { messages, onlineUsers, sendMessage } = useWebSocket(props.room)
const newMessage = ref('')
const messagesContainer = ref(null)

const formatTime = (timestamp) => {
  const date = new Date(timestamp)
  return date.toLocaleTimeString()
}

const handleSendMessage = () => {
  if (newMessage.value.trim()) {
    sendMessage(newMessage.value)
    newMessage.value = ''
  }
}

watch(messages, async () => {
  await nextTick()
  if (messagesContainer.value) {
    messagesContainer.value.scrollTop = messagesContainer.value.scrollHeight
  }
})

onMounted(async () => {
  await chat.loadHistory(props.room)
  messages.value = chat.messages
})
</script>
