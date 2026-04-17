<template>
  <n-layout has-sider class="app-layout">
    <AppSidebar />
    <n-layout>
      <AppHeader />
      <n-layout-content content-style="padding: 24px;" class="app-main">
        <router-view />
      </n-layout-content>
    </n-layout>
  </n-layout>
</template>

<script setup lang="ts">
import { NLayout, NLayoutContent } from 'naive-ui'
import AppHeader from './AppHeader.vue'
import AppSidebar from './AppSidebar.vue'
</script>

<style scoped>
.app-layout {
  height: 100vh;
  background: var(--bg-primary);
}

.app-main {
  background: var(--bg-primary);
  overflow-y: auto;
}
</style>
