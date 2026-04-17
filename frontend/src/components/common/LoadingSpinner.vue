<template>
  <div class="loading-spinner">
    <n-spin size="large" />
    <p v-if="text" class="loading-text">{{ text }}</p>
  </div>
</template>

<script setup lang="ts">
import { NSpin } from 'naive-ui'

defineProps<{
  text?: string
}>()
</script>

<style scoped>
.loading-spinner {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 40px;
  gap: 16px;
}

.loading-text {
  color: var(--text-secondary);
  font-size: 14px;
}
</style>
