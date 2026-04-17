<template>
  <div class="card-container">
    <div v-if="title" class="card-header">
      <span class="card-title">{{ title }}</span>
      <slot name="action"></slot>
    </div>
    <div class="card-body">
      <slot></slot>
    </div>
  </div>
</template>

<script setup lang="ts">
defineProps<{
  title?: string
}>()
</script>

<style scoped>
.card-container {
  background: var(--bg-card);
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-md);
  backdrop-filter: blur(var(--blur-strength));
  border: 1px solid var(--border);
  padding: 20px;
  margin-bottom: 16px;
}

.card-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 16px;
  font-size: 16px;
  font-weight: 600;
  color: var(--text-primary);
}

.card-title {
  display: flex;
  align-items: center;
  gap: 8px;
}
</style>
