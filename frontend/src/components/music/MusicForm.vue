<template>
  <div class="music-form">
    <div class="form-group">
      <label class="form-label">
        音乐描述 (Prompt)
        <span v-if="requiresPrompt" class="required">*</span>
        <span v-else class="optional">(可选)</span>
      </label>
      <n-input
        :value="prompt"
        @update:value="(val) => $emit('update:prompt', val)"
        type="textarea"
        :rows="3"
        :maxlength="2000"
        show-count
        :placeholder="promptPlaceholder"
      />
    </div>

    <div v-if="!isCoverModel" class="form-group">
      <div class="form-label-row">
        <label class="form-label">
          歌词内容 (Lyrics)
          <span v-if="requiresLyrics" class="required">*</span>
          <span v-else class="optional">(音乐-2.6: 必填)</span>
        </label>
        <n-button text type="primary" @click="showLyricsGenerator = true">
          <span>✨</span> 使用 AI 生成歌词
        </n-button>
      </div>
      <n-input
        :value="lyrics"
        @update:value="(val) => $emit('update:lyrics', val)"
        type="textarea"
        :rows="6"
        :maxlength="3500"
        show-count
        :placeholder="lyricsPlaceholder"
        :disabled="isInstrumental"
      />
      <p v-if="!isInstrumental" class="form-hint">支持结构标签: [Intro] [Verse] [Chorus] [Bridge] 等</p>
      <p class="form-hint">支持结构标签: [Intro] [Verse] [Chorus] [Bridge] 等</p>
    </div>

    <div v-if="isInstrumental" class="form-group">
      <n-checkbox v-model:checked="isInstrumental">
        纯音乐（无人声）
      </n-checkbox>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { NInput, NButton, NCheckbox } from 'naive-ui'
import type { MusicModel } from '@/types/music'

const props = defineProps<{
  model: MusicModel
  prompt: string
  lyrics: string
  audioUrl: string
  audioBase64: string
  isInstrumental: boolean
  isCoverModel: boolean
  requiresLyrics: boolean
  requiresPrompt: boolean
}>()

defineEmits<{
  'update:model': [value: MusicModel]
  'update:prompt': [value: string]
  'update:lyrics': [value: string]
  'update:audioUrl': [value: string]
  'update:audioBase64': [value: string]
  'update:isInstrumental': [value: boolean]
}>()

const isInstrumental = defineModel<boolean>('isInstrumental')
const prompt = defineModel<string>('prompt')
const lyrics = defineModel<string>('lyrics')

const isCoverModel = computed(() => props.isCoverModel)
const requiresLyrics = computed(() => props.requiresLyrics)
const requiresPrompt = computed(() => props.requiresPrompt)

const promptPlaceholder = computed(() => {
  if (isCoverModel.value) {
    return '描述想要的翻唱风格，如：爵士风格，女声，慢节奏'
  }
  if (isInstrumental.value) {
    return '描述纯音乐风格、情绪和场景，如：钢琴独奏，冥想，自然声音'
  }
  return '描述风格、情绪和场景，如：流行音乐, 难过, 适合在下雨的晚上'
})

const lyricsPlaceholder = computed(() => {
  if (isInstrumental.value) {
    return '纯音乐模式下无需歌词'
  }
  return '支持结构标签: [Intro] [Verse] [Chorus] [Bridge] 等\n\n或点击"使用 AI 生成歌词"创建新歌词'
})
</script>

<style scoped>
.music-form {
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

.form-label-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.required {
  color: var(--error);
}

.optional {
  color: var(--text-tertiary);
  font-weight: normal;
}

.form-hint {
  font-size: 12px;
  color: var(--text-tertiary);
  margin: 0;
}
</style>
