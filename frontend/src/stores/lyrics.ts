import { defineStore } from 'pinia'
import { ref } from 'vue'
import type { LyricsGenerateResponse, LyricsHistoryItem } from '@/types/lyrics'

export const useLyricsStore = defineStore('lyrics', () => {
  const currentResult = ref<LyricsGenerateResponse | null>(null)
  const history = ref<LyricsHistoryItem[]>([])

  const addToHistory = (result: LyricsGenerateResponse) => {
    const item: LyricsHistoryItem = {
      ...result,
      id: crypto.randomUUID(),
      createdAt: new Date().toISOString()
    }
    history.value.unshift(item)
    if (history.value.length > 50) {
      history.value = history.value.slice(0, 50)
    }
  }

  const clearHistory = () => {
    history.value = []
  }

  const setCurrentResult = (result: LyricsGenerateResponse) => {
    currentResult.value = result
  }

  return {
    currentResult,
    history,
    addToHistory,
    clearHistory,
    setCurrentResult
  }
})
