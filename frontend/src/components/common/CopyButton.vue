<template>
  <n-button
    size="small"
    :disabled="disabled"
    @click="handleCopy"
  >
    <template #icon>
      <span>{{ copied ? '✅' : '📋' }}</span>
    </template>
    {{ copied ? '已复制' : '复制' }}
  </n-button>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { NButton } from 'naive-ui'
import { useToast } from '@/composables/useToast'

const props = defineProps<{
  text: string
  disabled?: boolean
}>()

const toast = useToast()
const copied = ref(false)

const handleCopy = async () => {
  try {
    await navigator.clipboard.writeText(props.text)
    copied.value = true
    toast.success('已复制到剪贴板')
    setTimeout(() => {
      copied.value = false
    }, 2000)
  } catch {
    toast.error('复制失败')
  }
}
</script>
