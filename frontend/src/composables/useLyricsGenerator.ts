import { ref } from 'vue'
import { lyricsApi } from '@/api/lyrics'
import { useLyricsStore } from '@/stores/lyrics'
import type { LyricsGenerateRequest, LyricsGenerateResponse, LyricsMode } from '@/types/lyrics'

export function useLyricsGenerator() {
  const lyricsStore = useLyricsStore()

  const form = ref<Omit<LyricsGenerateRequest, 'mode'> & { mode: LyricsMode }>({
    mode: 'write_full_song',
    prompt: '',
    lyrics: '',
    title: ''
  })

  const result = ref<LyricsGenerateResponse | null>(null)
  const loading = ref(false)
  const error = ref<string | null>(null)

  const generate = async () => {
    loading.value = true
    error.value = null

    try {
      const request: LyricsGenerateRequest = {
        mode: form.value.mode,
        prompt: form.value.prompt || undefined,
        lyrics: form.value.lyrics || undefined,
        title: form.value.title || undefined
      }

      const response = await lyricsApi.generate(request)
      result.value = response
      lyricsStore.setCurrentResult(response)
      lyricsStore.addToHistory(response)
    } catch (err: unknown) {
      error.value = err instanceof Error ? err.message : '生成歌词失败'
      throw err
    } finally {
      loading.value = false
    }
  }

  const reset = () => {
    form.value = {
      mode: 'write_full_song',
      prompt: '',
      lyrics: '',
      title: ''
    }
    result.value = null
    error.value = null
  }

  const setLyricsFromHistory = (lyrics: LyricsGenerateResponse) => {
    form.value.mode = 'edit'
    form.value.lyrics = lyrics.lyrics
    form.value.title = lyrics.song_title
  }

  return {
    form,
    result,
    loading,
    error,
    generate,
    reset,
    setLyricsFromHistory
  }
}
