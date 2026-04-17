import { ref, computed } from 'vue'
import { musicApi } from '@/api/music'
import { useMusicStore } from '@/stores/music'
import { useSettingsStore } from '@/stores/settings'
import type {
  MusicGenerateRequest,
  MusicGenerateResponse,
  MusicModel,
  AudioSetting,
  SampleRate,
  Bitrate
} from '@/types/music'

export function useMusicGenerator() {
  const musicStore = useMusicStore()
  const settingsStore = useSettingsStore()

  const model = ref<MusicModel>(settingsStore.defaultModel)
  const prompt = ref('')
  const lyrics = ref('')
  const audioUrl = ref('')
  const audioBase64 = ref('')
  const stream = ref(false)
  const outputFormat = ref<'url' | 'hex'>('hex')
  const audioSetting = ref<AudioSetting>({
    sample_rate: settingsStore.defaultSampleRate,
    bitrate: settingsStore.defaultBitrate,
    format: 'mp3'
  })
  const aigcWatermark = ref(false)
  const lyricsOptimizer = ref(false)
  const isInstrumental = ref(false)

  const loading = ref(false)
  const error = ref<string | null>(null)
  const result = ref<MusicGenerateResponse | null>(null)

  const isCoverModel = computed(() => {
    return model.value === 'music-cover' || model.value === 'music-cover-free'
  })

  const requiresLyrics = computed(() => {
    const isMusicModel = model.value === 'music-2.6' || model.value === 'music-2.6-free'
    return isMusicModel && !isInstrumental.value
  })

  const requiresPrompt = computed(() => {
    const isMusicModel = model.value === 'music-2.6' || model.value === 'music-2.6-free'
    return isCoverModel.value || (isMusicModel && isInstrumental.value)
  })

  const generate = async () => {
    loading.value = true
    error.value = null

    try {
      const request: MusicGenerateRequest = {
        model: model.value,
        stream: stream.value,
        output_format: outputFormat.value,
        audio_setting: audioSetting.value,
        aigc_watermark: aigcWatermark.value,
        lyrics_optimizer: lyricsOptimizer.value,
        is_instrumental: isInstrumental.value
      }

      if (prompt.value) {
        request.prompt = prompt.value
      }

      if (lyrics.value && !isInstrumental.value) {
        request.lyrics = lyrics.value
      }

      if (isCoverModel.value) {
        if (audioUrl.value) {
          request.audio_url = audioUrl.value
        } else if (audioBase64.value) {
          request.audio_base64 = audioBase64.value
        }
      }

      const response = await musicApi.generate(request)
      result.value = response
      musicStore.currentResult = response
      musicStore.addToHistory(response, model.value, prompt.value)
    } catch (err: unknown) {
      error.value = err instanceof Error ? err.message : '生成音乐失败'
      throw err
    } finally {
      loading.value = false
    }
  }

  const reset = () => {
    model.value = settingsStore.defaultModel
    prompt.value = ''
    lyrics.value = ''
    audioUrl.value = ''
    audioBase64.value = ''
    stream.value = false
    outputFormat.value = 'hex'
    audioSetting.value = {
      sample_rate: settingsStore.defaultSampleRate,
      bitrate: settingsStore.defaultBitrate,
      format: 'mp3'
    }
    aigcWatermark.value = false
    lyricsOptimizer.value = false
    isInstrumental.value = false
    result.value = null
    error.value = null
  }

  const setLyricsFromGenerator = (lyricsText: string) => {
    lyrics.value = lyricsText
  }

  return {
    model,
    prompt,
    lyrics,
    audioUrl,
    audioBase64,
    stream,
    outputFormat,
    audioSetting,
    aigcWatermark,
    lyricsOptimizer,
    isInstrumental,
    loading,
    error,
    result,
    isCoverModel,
    requiresLyrics,
    requiresPrompt,
    generate,
    reset,
    setLyricsFromGenerator
  }
}
