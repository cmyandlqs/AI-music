<template>
  <n-modal v-model:show="show" preset="card" title="设置" style="width: 500px; max-width: 90vw;">
    <div class="settings-content">
      <ApiKeyInput />
      <n-divider />
      <DefaultSettings />
      <n-divider />
      <div class="settings-actions">
        <n-button type="error" ghost @click="handleReset">重置设置</n-button>
      </div>
    </div>
  </n-modal>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { NModal, NDivider, NButton, useMessage } from 'naive-ui'
import ApiKeyInput from './ApiKeyInput.vue'
import DefaultSettings from './DefaultSettings.vue'
import { useSettingsStore } from '@/stores/settings'

const props = defineProps<{
  show: boolean
}>()

const emit = defineEmits<{
  'update:show': [value: boolean]
}>()

const message = useMessage()
const settingsStore = useSettingsStore()

const show = computed({
  get: () => props.show,
  set: (value) => emit('update:show', value)
})

const handleReset = () => {
  settingsStore.resetSettings()
  message.success('设置已重置')
}
</script>

<style scoped>
.settings-content {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.settings-actions {
  display: flex;
  justify-content: flex-end;
}
</style>
