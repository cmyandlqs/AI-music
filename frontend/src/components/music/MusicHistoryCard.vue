<template>
  <div class="history-card" @click="$emit('click')">
    <div class="card-header">
      <span class="model-badge">{{ modelLabel }}</span>
      <span class="date">{{ formatDate(item.createdAt) }}</span>
    </div>
    <p v-if="item.prompt" class="prompt-preview">{{ truncateText(item.prompt, 60) }}</p>
    <div v-if="item.extra_info" class="extra-info">
      <span class="info-item">{{ formatDuration(item.extra_info.music_duration / 1000) }}</span>
      <span class="info-item">{{ formatFileSize(item.extra_info.music_size) }}</span>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import type { MusicHistoryItem } from '@/types/music'
import { MUSIC_MODELS } from '@/utils/constants'
import { formatDate, formatDuration, formatFileSize, truncateText } from '@/utils/formatters'

const props = defineProps<{
  item: MusicHistoryItem
}>()

defineEmits<{
  'click': []
}>()

const modelLabel = computed(() => {
  const model = MUSIC_MODELS.find((m) => m.value === props.item.model)
  return model?.label || props.item.model
})
</script>

<style scoped>
.history-card {
  background: var(--bg-card);
  border-radius: var(--radius-lg);
  padding: 16px;
  cursor: pointer;
  transition: all 0.2s;
  border: 1px solid var(--border);
}

.history-card:hover {
  box-shadow: var(--shadow-lg);
  transform: translateY(-2px);
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 8px;
}

.model-badge {
  padding: 2px 8px;
  border-radius: var(--radius-sm);
  font-size: 12px;
  background: rgba(0, 122, 255, 0.1);
  color: var(--primary);
}

.date {
  font-size: 12px;
  color: var(--text-tertiary);
}

.prompt-preview {
  font-size: 13px;
  color: var(--text-secondary);
  margin: 0 0 8px 0;
  line-height: 1.4;
}

.extra-info {
  display: flex;
  gap: 12px;
}

.info-item {
  font-size: 11px;
  color: var(--text-tertiary);
}
</style>
