<template>
  <div class="music-player">
    <div v-if="extraInfo" class="audio-info">
      <div class="info-item">
        <span class="info-label">时长</span>
        <span class="info-value">{{ formatDuration(extraInfo.music_duration / 1000) }}</span>
      </div>
      <div class="info-item">
        <span class="info-label">采样率</span>
        <span class="info-value">{{ extraInfo.music_sample_rate }} Hz</span>
      </div>
      <div class="info-item">
        <span class="info-label">声道</span>
        <span class="info-value">{{ extraInfo.music_channel === 2 ? '立体声' : '单声道' }}</span>
      </div>
      <div class="info-item">
        <span class="info-label">比特率</span>
        <span class="info-value">{{ extraInfo.bitrate }} bps</span>
      </div>
      <div class="info-item">
        <span class="info-label">文件大小</span>
        <span class="info-value">{{ formatFileSize(extraInfo.music_size) }}</span>
      </div>
    </div>

    <div class="player-controls">
      <div class="progress-container" ref="progressRef" @click="handleSeek">
        <div class="progress-bar" :style="{ width: progress + '%' }">
          <div class="progress-thumb"></div>
        </div>
      </div>

      <div class="time-display">
        <span class="current-time">{{ formatTime(currentTime) }}</span>
        <span class="duration">{{ formatTime(duration) }}</span>
      </div>

      <div class="controls">
        <button @click="handleTogglePlay" class="play-btn">
          <span v-if="isPlaying">⏸</span>
          <span v-else>▶️</span>
        </button>
      </div>
    </div>

    <div class="player-actions">
      <n-button @click="handleDownload">
        <template #icon>
          <span>💾</span>
        </template>
        下载 MP3
      </n-button>
      <n-button @click="$emit('regenerate')">
        <template #icon>
          <span>🔄</span>
        </template>
        重新生成
      </n-button>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, watch, onMounted, onUnmounted } from 'vue'
import { NButton } from 'naive-ui'
import { Howl } from 'howler'
import type { MusicExtraInfo } from '@/types/music'
import { formatDuration, formatFileSize } from '@/utils/formatters'

const props = defineProps<{
  audioData: string
  extraInfo?: MusicExtraInfo
}>()

defineEmits<{
  'regenerate': []
}>()

const sound = ref<Howl | null>(null)
const isPlaying = ref(false)
const progress = ref(0)
const currentTime = ref(0)
const duration = ref(0)
const progressRef = ref<HTMLElement>()

const hexToBlob = (hex: string): Blob => {
  const bytes = new Uint8Array(hex.length / 2)
  for (let i = 0; i < bytes.length; i++) {
    bytes[i] = parseInt(hex.substr(i * 2, 2), 16)
  }
  return new Blob([bytes], { type: 'audio/mpeg' })
}

const loadAudio = () => {
  if (sound.value) {
    sound.value.unload()
  }

  const blob = hexToBlob(props.audioData)
  const audioUrl = URL.createObjectURL(blob)

  sound.value = new Howl({
    src: [audioUrl],
    html5: true,
    onplay: () => {
      isPlaying.value = true
      updateProgress()
    },
    onpause: () => {
      isPlaying.value = false
    },
    onend: () => {
      isPlaying.value = false
    },
    onload: () => {
      duration.value = sound.value!.duration()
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

const handleTogglePlay = () => {
  if (!sound.value) return

  if (isPlaying.value) {
    sound.value.pause()
  } else {
    sound.value.play()
  }
}

const handleSeek = (e: MouseEvent) => {
  if (!sound.value || !progressRef.value) return

  const rect = progressRef.value.getBoundingClientRect()
  const percent = (e.clientX - rect.left) / rect.width
  sound.value.seek(duration.value * percent)
  currentTime.value = duration.value * percent
  progress.value = percent * 100
}

const formatTime = (seconds: number): string => {
  const mins = Math.floor(seconds / 60)
  const secs = Math.floor(seconds % 60)
  return `${mins}:${secs.toString().padStart(2, '0')}`
}

const handleDownload = () => {
  const blob = hexToBlob(props.audioData)
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = `ai-music-${Date.now()}.mp3`
  a.click()
  URL.revokeObjectURL(url)
}

watch(() => props.audioData, () => {
  loadAudio()
})

onMounted(() => {
  loadAudio()
})

onUnmounted(() => {
  if (sound.value) {
    sound.value.unload()
  }
})
</script>

<style scoped>
.music-player {
  padding: 20px;
  background: rgba(0, 0, 0, 0.02);
  border-radius: var(--radius-lg);
  margin-top: 16px;
}

.audio-info {
  display: flex;
  flex-wrap: wrap;
  gap: 16px;
  margin-bottom: 20px;
  padding-bottom: 16px;
  border-bottom: 1px solid var(--border);
}

.info-item {
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.info-label {
  font-size: 11px;
  color: var(--text-tertiary);
  text-transform: uppercase;
}

.info-value {
  font-size: 14px;
  font-weight: 500;
  color: var(--text-primary);
}

.player-controls {
  margin-bottom: 16px;
}

.progress-container {
  height: 4px;
  background: rgba(0, 0, 0, 0.1);
  border-radius: 2px;
  cursor: pointer;
  margin-bottom: 12px;
}

.progress-bar {
  height: 100%;
  background: linear-gradient(90deg, var(--primary), var(--info));
  border-radius: 2px;
  position: relative;
  transition: width 0.1s linear;
}

.progress-thumb {
  width: 12px;
  height: 12px;
  background: white;
  border-radius: 50%;
  box-shadow: 0 1px 4px rgba(0, 0, 0, 0.2);
  position: absolute;
  right: -6px;
  top: -4px;
}

.time-display {
  display: flex;
  justify-content: space-between;
  font-size: 12px;
  color: var(--text-secondary);
  margin-bottom: 16px;
}

.controls {
  display: flex;
  justify-content: center;
}

.play-btn {
  width: 48px;
  height: 48px;
  border-radius: 50%;
  background: var(--primary);
  border: none;
  color: white;
  font-size: 20px;
  cursor: pointer;
  transition: transform 0.2s;
}

.play-btn:hover {
  transform: scale(1.05);
}

.play-btn:active {
  transform: scale(0.95);
}

.player-actions {
  display: flex;
  justify-content: center;
  gap: 12px;
}
</style>
