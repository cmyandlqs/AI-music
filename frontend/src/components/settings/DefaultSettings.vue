<template>
  <div class="default-settings">
    <div class="form-group">
      <label class="form-label">默认音乐模型</label>
      <n-select
        :value="settingsStore.defaultModel"
        @update:value="(val) => settingsStore.defaultModel = val"
        :options="modelOptions"
        placeholder="选择默认模型"
      />
    </div>

    <div class="form-group">
      <label class="form-label">默认采样率</label>
      <n-select
        :value="settingsStore.defaultSampleRate"
        @update:value="(val) => settingsStore.defaultSampleRate = val"
        :options="sampleRateOptions"
        placeholder="选择采样率"
      />
    </div>

    <div class="form-group">
      <label class="form-label">默认比特率</label>
      <n-select
        :value="settingsStore.defaultBitrate"
        @update:value="(val) => settingsStore.defaultBitrate = val"
        :options="bitrateOptions"
        placeholder="选择比特率"
      />
    </div>

    <div class="form-group">
      <label class="form-label">请求超时时间（秒）</label>
      <n-input-number
        :value="settingsStore.requestTimeout"
        @update:value="(val) => settingsStore.requestTimeout = val"
        :min="30"
        :max="300"
        placeholder="请求超时时间"
      />
    </div>
  </div>
</template>

<script setup lang="ts">
import { NSelect, NInputNumber } from 'naive-ui'
import { useSettingsStore } from '@/stores/settings'
import { MUSIC_MODELS, SAMPLE_RATES, BITRATES } from '@/utils/constants'

const settingsStore = useSettingsStore()

const modelOptions = MUSIC_MODELS.map((m) => ({
  label: m.label,
  value: m.value
}))

const sampleRateOptions = SAMPLE_RATES.map((s) => ({
  label: s.label,
  value: s.value
}))

const bitrateOptions = BITRATES.map((b) => ({
  label: b.label,
  value: b.value
}))
</script>

<style scoped>
.default-settings {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.form-label {
  font-size: 13px;
  font-weight: 500;
  color: var(--text-secondary);
}
</style>
