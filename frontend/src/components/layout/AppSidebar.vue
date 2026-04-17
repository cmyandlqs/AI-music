<template>
  <n-layout-sider
    bordered
    :width="200"
    :native-scrollbar="false"
    class="app-sidebar"
  >
    <div class="sidebar-content">
      <n-menu
        v-model:value="activeKey"
        :options="menuOptions"
        @update:value="handleMenuSelect"
      />
    </div>
  </n-layout-sider>
</template>

<script setup lang="ts">
import { ref, computed, h } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { NLayoutSider, NMenu, type MenuOption } from 'naive-ui'
import type { Component } from 'vue'

const router = useRouter()
const route = useRoute()

const activeKey = computed(() => route.name as string | undefined)

const renderMenuIcon = (icon: string) => {
  return () => h('span', {}, { default: () => icon })
}

const menuOptions: MenuOption[] = [
  {
    label: '创建',
    key: 'create',
    type: 'group',
    children: [
      {
        label: '歌词生成',
        key: 'lyrics',
        icon: renderMenuIcon('🎵')
      },
      {
        label: '音乐生成',
        key: 'music',
        icon: renderMenuIcon('🎹')
      }
    ]
  },
  {
    label: '历史',
    key: 'history',
    icon: renderMenuIcon('📚')
  },
  {
    label: '设置',
    key: 'settings',
    icon: renderMenuIcon('⚙️')
  }
]

const handleMenuSelect = (key: string) => {
  router.push({ name: key })
}
</script>

<style scoped>
.app-sidebar {
  background: var(--bg-sidebar);
  backdrop-filter: blur(var(--blur-strength));
}

.sidebar-content {
  padding: 12px 0;
}
</style>
