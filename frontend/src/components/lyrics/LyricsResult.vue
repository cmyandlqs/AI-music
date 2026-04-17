<template>
  <CardContainer title="📝 生成结果">
    <div class="lyrics-result">
      <div class="result-header">
        <div class="song-info">
          <h3 class="song-title">{{ result.song_title }}</h3>
          <div class="style-tags">
            <span
              v-for="tag in tags"
              :key="tag"
              class="tag"
            >
              {{ tag }}
            </span>
          </div>
        </div>
      </div>

      <div class="lyrics-content">
        <pre class="lyrics-text">{{ result.lyrics }}</pre>
      </div>

      <div class="result-actions">
        <CopyButton :text="result.lyrics" />
        <n-button type="primary" ghost @click="$emit('use-for-music')">
          <template #icon>
            <span>📤</span>
          </template>
          用于音乐生成
        </n-button>
        <n-button @click="$emit('regenerate')">
          <template #icon>
            <span>🔄</span>
          </template>
          重新生成
        </n-button>
      </div>
    </div>
  </CardContainer>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { NButton } from 'naive-ui'
import CardContainer from '@/components/common/CardContainer.vue'
import CopyButton from '@/components/common/CopyButton.vue'
import type { LyricsGenerateResponse } from '@/types/lyrics'

const props = defineProps<{
  result: LyricsGenerateResponse
}>()

defineEmits<{
  'copy': []
  'use-for-music': []
  'regenerate': []
}>()

const tags = computed(() => {
  return props.result.style_tags.split(',').map((t) => t.trim()).filter(Boolean)
})
</script>

<style scoped>
.lyrics-result {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.result-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
}

.song-title {
  font-size: 18px;
  font-weight: 600;
  color: var(--text-primary);
  margin-bottom: 8px;
}

.style-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
}

.tag {
  display: inline-block;
  padding: 2px 8px;
  border-radius: var(--radius-sm);
  font-size: 12px;
  background: rgba(0, 122, 255, 0.1);
  color: var(--primary);
}

.lyrics-content {
  background: rgba(0, 0, 0, 0.02);
  border-radius: var(--radius-md);
  padding: 16px;
  max-height: 400px;
  overflow-y: auto;
}

.lyrics-text {
  font-family: inherit;
  font-size: 14px;
  line-height: 1.8;
  color: var(--text-primary);
  white-space: pre-wrap;
  margin: 0;
}

.result-actions {
  display: flex;
  gap: 12px;
  justify-content: flex-end;
}
</style>
