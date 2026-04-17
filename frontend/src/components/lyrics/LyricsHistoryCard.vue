<template>
  <div class="history-card" @click="$emit('click')">
    <div class="card-header">
      <h4 class="song-title">{{ item.song_title }}</h4>
      <span class="date">{{ formatDate(item.createdAt) }}</span>
    </div>
    <div class="style-tags">
      <span v-for="tag in tags" :key="tag" class="tag">{{ tag }}</span>
    </div>
    <p class="lyrics-preview">{{ preview }}</p>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import type { LyricsHistoryItem } from '@/types/lyrics'
import { formatDate, truncateText } from '@/utils/formatters'

const props = defineProps<{
  item: LyricsHistoryItem
}>()

defineEmits<{
  'click': []
}>()

const tags = computed(() => {
  return props.item.style_tags.split(',').map((t) => t.trim()).filter(Boolean).slice(0, 3)
})

const preview = computed(() => {
  return truncateText(props.item.lyrics.replace(/\[.*?\]/g, ''), 100)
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

.song-title {
  font-size: 14px;
  font-weight: 600;
  color: var(--text-primary);
}

.date {
  font-size: 12px;
  color: var(--text-tertiary);
}

.style-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 4px;
  margin-bottom: 8px;
}

.tag {
  padding: 1px 6px;
  border-radius: 4px;
  font-size: 10px;
  background: rgba(0, 122, 255, 0.1);
  color: var(--primary);
}

.lyrics-preview {
  font-size: 12px;
  color: var(--text-secondary);
  line-height: 1.5;
  margin: 0;
}
</style>
