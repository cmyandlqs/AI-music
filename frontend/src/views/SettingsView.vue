<template>
  <div class="settings-view">
    <CardContainer title="⚙️ 应用设置">
      <div class="settings-content">
        <ApiKeyInput />
        <n-divider />
        <DefaultSettings />
      </div>
    </CardContainer>

    <CardContainer title="🔧 高级设置">
      <div class="danger-zone">
        <h4>危险区域</h4>
        <p>此操作不可逆</p>
        <n-button type="error" ghost @click="handleResetAll">
          重置所有设置
        </n-button>
      </div>
    </CardContainer>
  </div>
</template>

<script setup lang="ts">
import { NDivider, NButton, useMessage } from 'naive-ui'
import CardContainer from '@/components/common/CardContainer.vue'
import ApiKeyInput from '@/components/settings/ApiKeyInput.vue'
import DefaultSettings from '@/components/settings/DefaultSettings.vue'
import { useSettingsStore } from '@/stores/settings'

const message = useMessage()
const settingsStore = useSettingsStore()

const handleResetAll = () => {
  settingsStore.resetSettings()
  message.success('所有设置已重置')
}
</script>

<style scoped>
.settings-view {
  max-width: 600px;
  margin: 0 auto;
}

.settings-content {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.danger-zone {
  padding: 16px;
  border: 1px solid var(--error);
  border-radius: var(--radius-md);
  background: rgba(255, 59, 48, 0.05);
}

.danger-zone h4 {
  margin: 0 0 8px 0;
  color: var(--error);
}

.danger-zone p {
  margin: 0 0 16px 0;
  font-size: 13px;
  color: var(--text-secondary);
}
</style>
