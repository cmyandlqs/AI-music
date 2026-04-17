import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { useLocalStorage } from '@vueuse/core'
import type { MusicModel, SampleRate, Bitrate } from '@/types/music'

export const useSettingsStore = defineStore('settings', () => {
  const apiKey = useLocalStorage('ai-music-api-key', '')
  const defaultModel = useLocalStorage<MusicModel>('ai-music-default-model', 'music-2.6-free')
  const defaultSampleRate = useLocalStorage<SampleRate>('ai-music-sample-rate', 44100)
  const defaultBitrate = useLocalStorage<Bitrate>('ai-music-bitrate', 256000)
  const requestTimeout = useLocalStorage('ai-music-timeout', 120)

  const macOSTheme = computed(() => ({
    common: {
      primaryColor: '#007AFF',
      primaryColorHover: '#0051D5',
      primaryColorPressed: '#004BB8',
      primaryColorSuppl: '#007AFF',
      borderRadius: '10px',
      boxShadow: '0 2px 8px rgba(0,0,0,0.08)',
      errorColor: '#FF4D4F',
      successColor: '#52C41A',
      warningColor: '#FAAD14'
    },
    // 深色模式优化
    Dropdown: {
      color: 'rgba(30, 30, 30, 0.8)',
      boxShadow: '0 2px 8px rgba(0, 0, 0, 0.4)'
    },
    Card: {
      color: 'rgba(30, 30, 30, 0.8)'
    },
    Input: {
      color: '#2D2D2D',
      colorFocus: 'rgba(0, 122, 255, 0.1)'
    },
    Button: {
      borderRadiusSmall: '8px',
      borderRadiusMedium: '10px',
      borderRadiusLarge: '12px'
    },
    Input: {
      borderRadius: '8px'
    },
    Card: {
      borderRadius: '12px'
    },
    Switch: {
      railColor: '#E5E5EA'
    }
  }))

  const resetSettings = () => {
    apiKey.value = ''
    defaultModel.value = 'music-2.6-free'
    defaultSampleRate.value = 44100
    defaultBitrate.value = 256000
    requestTimeout.value = 120
  }

  return {
    apiKey,
    defaultModel,
    defaultSampleRate,
    defaultBitrate,
    requestTimeout,
    macOSTheme,
    resetSettings
  }
})
