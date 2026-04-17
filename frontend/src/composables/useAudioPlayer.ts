import { ref, onUnmounted, watch } from 'vue'
import { Howl } from 'howler'

export interface UseAudioPlayerOptions {
  onEnded?: () => void
  onLoad?: () => void
  onPlay?: () => void
  onPause?: () => void
}

export function useAudioPlayer(options: UseAudioPlayerOptions = {}) {
  const sound = ref<Howl | null>(null)
  const isPlaying = ref(false)
  const progress = ref(0)
  const currentTime = ref(0)
  const duration = ref(0)
  const isLoaded = ref(false)

  const hexToBlob = (hex: string): Blob => {
    const bytes = new Uint8Array(hex.length / 2)
    for (let i = 0; i < bytes.length; i++) {
      bytes[i] = parseInt(hex.substr(i * 2, 2), 16)
    }
    return new Blob([bytes], { type: 'audio/mpeg' })
  }

  const loadAudio = (hexData: string) => {
    if (sound.value) {
      sound.value.unload()
    }

    const blob = hexToBlob(hexData)
    const audioUrl = URL.createObjectURL(blob)

    sound.value = new Howl({
      src: [audioUrl],
      html5: true,
      onplay: () => {
        isPlaying.value = true
        options.onPlay?.()
        updateProgress()
      },
      onpause: () => {
        isPlaying.value = false
        options.onPause?.()
      },
      onend: () => {
        isPlaying.value = false
        options.onEnded?.()
      },
      onload: () => {
        isLoaded.value = true
        duration.value = sound.value!.duration()
        options.onLoad?.()
      }
    })
  }

  const updateProgress = () => {
    if (!sound.value || !isPlaying.value) return

    const seek = sound.value.seek() as number
    currentTime.value = seek
    progress.value = duration.value > 0 ? (seek / duration.value) * 100 : 0

    requestAnimationFrame(updateProgress)
  }

  const togglePlay = () => {
    if (!sound.value) return

    if (isPlaying.value) {
      sound.value.pause()
    } else {
      sound.value.play()
    }
  }

  const seek = (percent: number) => {
    if (!sound.value) return
    sound.value.seek(duration.value * percent)
    currentTime.value = duration.value * percent
    progress.value = percent * 100
  }

  const formatTime = (seconds: number): string => {
    const mins = Math.floor(seconds / 60)
    const secs = Math.floor(seconds % 60)
    return `${mins}:${secs.toString().padStart(2, '0')}`
  }

  const download = (filename: string, hexData: string) => {
    const blob = hexToBlob(hexData)
    const url = URL.createObjectURL(blob)
    const a = document.createElement('a')
    a.href = url
    a.download = filename
    a.click()
    URL.revokeObjectURL(url)
  }

  onUnmounted(() => {
    if (sound.value) {
      sound.value.unload()
    }
  })

  return {
    sound,
    isPlaying,
    progress,
    currentTime,
    duration,
    isLoaded,
    loadAudio,
    togglePlay,
    seek,
    formatTime,
    download
  }
}
