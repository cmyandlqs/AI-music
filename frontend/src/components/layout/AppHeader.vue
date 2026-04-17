<template>
  <n-layout-header class="app-header">
    <div class="header-left">
      <h1 class="app-title">{{ appName }}</h1>
    </div>
    <div class="header-right">
      <n-button quaternary @click="showSettings = true">
        <template #icon>
          <span>⚙️</span>
        </template>
      </n-button>
    </div>
  </n-layout-header>

  <SettingsModal v-model:show="showSettings" />
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { NLayoutHeader, NButton } from 'naive-ui'
import SettingsModal from '@/components/settings/SettingsModal.vue'

const appName = import.meta.env.VITE_APP_NAME || 'AI Music Generator'
const showSettings = ref(false)
</script>

<style scoped>
.app-header {
  height: 56px;
  background: var(--bg-card);
  backdrop-filter: blur(var(--blur-strength));
  border-bottom: 1px solid var(--border);
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 24px;
}

.app-title {
  font-size: 18px;
  font-weight: 600;
  color: var(--text-primary);
}
</style>
