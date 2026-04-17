<template>
  <div class="cover-settings">
    <div class="form-group">
      <label class="form-label">参考音频源</label>
      <n-radio-group v-model:value="audioSource">
        <n-radio-button value="url">
          音频 URL
        </n-radio-button>
        <n-radio-button value="base64">
          Base64 编码
        </n-radio-button>
      </n-radio-group>
    </div>

    <div v-if="audioSource === 'url'" class="form-group">
      <label class="form-label">音频 URL</label>
      <n-input
        v-model:value="audioUrl"
        placeholder="https://example.com/audio.mp3"
      />
      <p class="form-hint">要求: 6秒-6分钟, 最大50MB, 支持常见格式</p>
    </div>

    <div v-else class="form-group">
      <label class="form-label">Base64 编码音频</label>
      <n-input
        v-model:value="audioBase64"
        type="textarea"
        :rows="4"
        placeholder="粘贴 Base64 编码的音频数据"
      />
      <n-button @click="handleFileUpload">
        <template #icon>
          <span>📁</span>
        </template>
        上传音频文件并自动编码
      </n-button>
      <input
        ref="fileInput"
        type="file"
        accept="audio/*"
        style="display: none"
        @change="handleFileChange"
      />
    </div>

    <div class="form-group">
      <label class="form-label">
        目标风格描述 (必填)
        <span class="char-count">{{ prompt.length }}/300</span>
      </label>
      <n-input
        :value="prompt"
        @update:value="(val) => $emit('update:prompt', val)"
        type="textarea"
        :rows="3"
        :maxlength="300"
        placeholder="描述想要的翻唱风格，如：爵士风格，女声"
      />
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { NRadioGroup, NRadioButton, NInput, NButton } from 'naive-ui'

const props = defineProps<{
  audioUrl: string
  audioBase64: string
  prompt: string
}>()

const emit = defineEmits<{
  'update:audioUrl': [value: string]
  'update:audioBase64': [value: string]
  'update:prompt': [value: string]
}>()

const audioUrl = defineModel<string>('audioUrl')
const audioBase64 = defineModel<string>('audioBase64')
const prompt = defineModel<string>('prompt')

const audioSource = ref<'url' | 'base64'>('url')
const fileInput = ref<HTMLInputElement>()

const handleFileUpload = () => {
  fileInput.value?.click()
}

const handleFileChange = async (event: Event) => {
  const target = event.target as HTMLInputElement
  const file = target.files?.[0]
  if (!file) return

  const reader = new FileReader()
  reader.onload = () => {
    const base64 = reader.result as string
    audioBase64.value = base64.split(',')[1]
  }
  reader.readAsDataURL(file)
}
</script>

<style scoped>
.cover-settings {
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
  display: flex;
  justify-content: space-between;
}

.char-count {
  font-weight: normal;
  color: var(--text-tertiary);
}

.form-hint {
  font-size: 12px;
  color: var(--text-tertiary);
  margin: 0;
}
</style>
