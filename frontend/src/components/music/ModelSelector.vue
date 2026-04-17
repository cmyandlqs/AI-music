<template>
  <div class="model-selector">
    <n-radio-group v-model:value="selectedModel" name="model-selector">
      <div class="model-list">
        <div
          v-for="model in models"
          :key="model.value"
          class="model-item"
          :class="{ selected: selectedModel === model.value }"
        >
          <n-radio :value="model.value">
            <div class="model-content">
              <div class="model-header">
                <span class="model-label">{{ model.label }}</span>
                <n-tag v-if="model.isPaid" type="warning" size="small">
                  付费
                </n-tag>
              </div>
              <p class="model-description">{{ model.description }}</p>
            </div>
          </n-radio>
        </div>
      </div>
    </n-radio-group>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { NRadioGroup, NRadio, NTag } from 'naive-ui'
import type { MusicModel } from '@/types/music'
import { MUSIC_MODELS } from '@/utils/constants'

const props = defineProps<{
  model: MusicModel
}>()

const emit = defineEmits<{
  'update:model': [value: MusicModel]
}>()

const models = MUSIC_MODELS

const selectedModel = computed({
  get: () => props.model,
  set: (value) => emit('update:model', value)
})
</script>

<style scoped>
.model-selector {
  width: 100%;
}

.model-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.model-item {
  padding: 12px 16px;
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  cursor: pointer;
  transition: all 0.2s;
}

.model-item:hover {
  border-color: var(--primary);
  background: rgba(0, 122, 255, 0.02);
}

.model-item.selected {
  border-color: var(--primary);
  background: rgba(0, 122, 255, 0.05);
}

.model-content {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.model-header {
  display: flex;
  align-items: center;
  gap: 8px;
}

.model-label {
  font-weight: 500;
  color: var(--text-primary);
}

.model-description {
  font-size: 12px;
  color: var(--text-secondary);
  margin: 0;
}
</style>
