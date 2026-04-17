<template>
  <div class="form-group">
    <label class="form-label">API Key</label>
    <n-input
      :value="settingsStore.apiKey"
      @update:value="(val) => settingsStore.apiKey = val"
      type="password"
      show-password-on="click"
      placeholder="sk-cp-xxxx..."
    />
    <p class="form-hint">
      <a href="https://platform.minimaxi.com/" target="_blank" rel="noopener">
        🔑 获取 API Key
      </a>
    </p>
  </div>
</template>

<script setup lang="ts">
import { NInput } from 'naive-ui'
import { useSettingsStore } from '@/stores/settings'

const settingsStore = useSettingsStore()
</script>

<style scoped>
.form-group {
  margin-bottom: 16px;
}

.form-label {
  display: block;
  font-size: 13px;
  font-weight: 500;
  color: var(--text-secondary);
  margin-bottom: 6px;
}

.form-hint {
  font-size: 12px;
  color: var(--text-tertiary);
  margin-top: 6px;
}
</style>
