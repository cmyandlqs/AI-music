import { defineStore } from 'pinia'
import { ref } from 'vue'
import type { MusicGenerateRequest, MusicGenerateResponse, MusicHistoryItem, MusicModel } from '@/types/music'

export const useMusicStore = defineStore('music', () => {
  const currentRequest = ref<MusicGenerateRequest | null>(null)
  const currentResult = ref<MusicGenerateResponse | null>(null)
  const history = ref<MusicHistoryItem[]>([])
  const isGenerating = ref(false)

  const addToHistory = (result: MusicGenerateResponse, model: MusicModel, prompt?: string) => {
    const item: MusicHistoryItem = {
      ...result,
      id: crypto.randomUUID(),
      model,
      prompt,
      createdAt: new Date().toISOString()
    }
    history.value.unshift(item)
    if (history.value.length > 20) {
      history.value = history.value.slice(0, 20)
    }
  }

  const clearHistory = () => {
    history.value = []
  }

  return {
    currentRequest,
    currentResult,
    history,
    isGenerating,
    addToHistory,
    clearHistory
  }
})
