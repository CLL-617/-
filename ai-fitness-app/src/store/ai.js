import { defineStore } from 'pinia'
import { ref } from 'vue'

export const useAIStore = defineStore('ai', () => {
  const chatHistory = ref([])
  const lastReport = ref(null)

  function addMessage(role, content) {
    chatHistory.value.push({ role, content, timestamp: Date.now() })
  }

  function clearHistory() {
    chatHistory.value = []
  }

  function setReport(report) {
    lastReport.value = report
  }

  return {
    chatHistory,
    lastReport,
    addMessage,
    clearHistory,
    setReport
  }
})
