<template>
  <div class="lyrics-form">
    <div class="form-group">
      <label class="form-label">生成模式</label>
      <n-radio-group :value="mode" @update:value="(val) => $emit('update:mode', val)" name="lyrics-mode">
        <n-radio-button value="write_full_song">
          写完整歌曲
        </n-radio-button>
        <n-radio-button value="edit">
          编辑/续写歌词
        </n-radio-button>
      </n-radio-group>
    </div>

    <div class="form-group">
      <label class="form-label">提示词 (Prompt)</label>
      <n-input
        :value="prompt"
        @update:value="(val) => $emit('update:prompt', val)"
        type="textarea"
        :rows="4"
        :maxlength="2000"
        show-count
        placeholder="描述歌曲主题、风格或编辑方向... 留空时随机生成"
      />
    </div>

    <div class="form-group">
      <label class="form-label">歌曲标题 (可选)</label>
      <n-input
        :value="title"
        @update:value="(val) => $emit('update:title', val)"
        placeholder="输入歌曲标题"
        :maxlength="100"
        show-count
      />
    </div>

    <div v-if="mode === 'edit'" class="form-group">
      <label class="form-label">原始歌词</label>
      <n-input
        :value="lyrics"
        @update:value="(val) => $emit('update:lyrics', val)"
        type="textarea"
        :rows="6"
        :maxlength="3500"
        show-count
        placeholder="粘贴或输入要编辑/续写的歌词"
      />
    </div>

    <div class="form-actions">
      <n-button
        type="primary"
        :loading="loading"
        :disabled="mode === 'edit' && !lyrics"
        @click="$emit('generate')"
      >
        <template #icon>
          <span>✨</span>
        </template>
        生成歌词
      </n-button>
    </div>
  </div>
</template>

<script setup lang="ts">
import { NRadioGroup, NRadioButton, NInput, NButton } from 'naive-ui'
import type { LyricsMode } from '@/types/lyrics'

defineProps<{
  mode: LyricsMode
  prompt: string
  lyrics: string
  title: string
  loading: boolean
}>()

defineEmits<{
  'update:mode': [value: LyricsMode]
  'update:prompt': [value: string]
  'update:lyrics': [value: string]
  'update:title': [value: string]
  'generate': []
}>()
</script>

<style scoped>
.lyrics-form {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.form-label {
  font-size: 13px;
  font-weight: 500;
  color: var(--text-secondary);
}

.form-actions {
  display: flex;
  justify-content: flex-end;
  margin-top: 8px;
}
</style>
