<template>
  <div class="lyrics-generator">
    <CardContainer title="🎵 歌词生成">
      <LyricsForm
        v-model:mode="form.mode"
        v-model:prompt="form.prompt"
        v-model:lyrics="form.lyrics"
        v-model:title="form.title"
        :loading="loading"
        @generate="handleGenerate"
      />
    </CardContainer>

    <LyricsResult
      v-if="result"
      :result="result"
      @copy="handleCopy"
      @use-for-music="handleUseForMusic"
      @regenerate="handleRegenerate"
    />
  </div>
</template>

<script setup lang="ts">
import { useRouter } from 'vue-router'
import CardContainer from '@/components/common/CardContainer.vue'
import LyricsForm from './LyricsForm.vue'
import LyricsResult from './LyricsResult.vue'
import { useLyricsGenerator } from '@/composables/useLyricsGenerator'
import { useToast } from '@/composables/useToast'

const router = useRouter()
const toast = useToast()

const { form, result, loading, generate, setLyricsFromHistory } = useLyricsGenerator()

const handleGenerate = async () => {
  try {
    await generate()
    toast.success('歌词生成成功！')
  } catch {
    toast.error('歌词生成失败')
  }
}

const handleCopy = async () => {
  if (result.value) {
    await navigator.clipboard.writeText(result.value.lyrics)
    toast.success('已复制到剪贴板')
  }
}

const handleUseForMusic = () => {
  if (result.value) {
    router.push({
      name: 'music',
      query: { lyrics: result.value.lyrics }
    })
  }
}

const handleRegenerate = () => {
  setLyricsFromHistory(result.value!)
  handleGenerate()
}
</script>

<style scoped>
.lyrics-generator {
  max-width: 800px;
  margin: 0 auto;
}
</style>
