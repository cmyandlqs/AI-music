<template>
  <div class="music-generator">
    <CardContainer title="🎹 模型选择">
      <ModelSelector v-model="model" />
    </CardContainer>

    <CardContainer title="⚙️ 音乐参数">
      <MusicForm
        v-model:model="model"
        v-model:prompt="prompt"
        v-model:lyrics="lyrics"
        v-model:audioUrl="audioUrl"
        v-model:audioBase64="audioBase64"
        v-model:isInstrumental="isInstrumental"
        :is-cover-model="isCoverModel"
        :requires-lyrics="requiresLyrics"
        :requires-prompt="requiresPrompt"
      />
    </CardContainer>

    <CardContainer title="🔧 高级设置">
      <AdvancedSettings
        v-model:stream="stream"
        v-model:outputFormat="outputFormat"
        v-model:audioSetting="audioSetting"
        v-model:aigcWatermark="aigcWatermark"
        v-model:lyricsOptimizer="lyricsOptimizer"
        v-model:isInstrumental="isInstrumental"
        :model="model"
      />
    </CardContainer>

    <CardContainer v-if="isCoverModel" title="🎤 翻唱设置">
      <CoverSettings
        v-model:audioUrl="audioUrl"
        v-model:audioBase64="audioBase64"
        v-model:prompt="prompt"
      />
    </CardContainer>

    <CardContainer title="🎵 生成与预览">
      <div class="generate-section">
        <n-button
          type="primary"
          size="large"
          :loading="loading"
          :disabled="!canGenerate"
          @click="handleGenerate"
        >
          <template #icon>
            <span>🚀</span>
          </template>
          生成音乐
        </n-button>
      </div>

      <ErrorAlert v-if="error" :message="error" title="生成失败" />

      <MusicPlayer
        v-if="result && result.audio"
        :audio-data="result.audio"
        :extra-info="result.extra_info"
      />
    </CardContainer>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import { NButton } from 'naive-ui'
import CardContainer from '@/components/common/CardContainer.vue'
import ErrorAlert from '@/components/common/ErrorAlert.vue'
import ModelSelector from './ModelSelector.vue'
import MusicForm from './MusicForm.vue'
import AdvancedSettings from './AdvancedSettings.vue'
import CoverSettings from './CoverSettings.vue'
import MusicPlayer from './MusicPlayer.vue'
import { useMusicGenerator } from '@/composables/useMusicGenerator'
import { useToast } from '@/composables/useToast'

const route = useRoute()
const toast = useToast()

const {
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
  setLyricsFromGenerator
} = useMusicGenerator()

const canGenerate = computed(() => {
  if (isCoverModel.value) {
    return (audioUrl.value || audioBase64.value) && prompt.value
  }
  if (isInstrumental.value) {
    return prompt.value
  }
  return lyrics.value
})

const handleGenerate = async () => {
  try {
    await generate()
    toast.success('音乐生成成功！')
  } catch {
    toast.error('音乐生成失败')
  }
}

if (route.query.lyrics) {
  setLyricsFromGenerator(route.query.lyrics as string)
}
</script>

<style scoped>
.music-generator {
  max-width: 800px;
  margin: 0 auto;
}

.generate-section {
  display: flex;
  justify-content: center;
  margin-bottom: 24px;
}
</style>
