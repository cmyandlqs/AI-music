<template>
  <n-alert v-if="message" type="error" :title="title" :show-icon="true">
    {{ message }}
  </n-alert>
</template>

<script setup lang="ts">
import { NAlert } from 'naive-ui'

defineProps<{
  title?: string
  message: string
}>()
</script>
