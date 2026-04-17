<template>
  <div class="advanced-settings">
    <n-collapse>
      <n-collapse-item name="advanced">
        <template #header>
          <span class="collapse-header">🔧 高级设置</span>
        </template>

        <div class="settings-content">
          <div class="settings-group">
            <label class="form-label">生成选项</label>
            <div class="checkbox-list">
              <n-checkbox :value="stream" @update:value="(val) => $emit('update:stream', val)">
                流式传输
              </n-checkbox>
              <n-checkbox :value="aigcWatermark" @update:value="(val) => $emit('update:aigcWatermark', val)">
                添加水印
              </n-checkbox>
              <n-checkbox :value="lyricsOptimizer" @update:value="(val) => $emit('update:lyricsOptimizer', val)">
                自动优化歌词
              </n-checkbox>
              <n-checkbox :value="isInstrumental" @update:value="(val) => $emit('update:isInstrumental', val)">
                纯音乐（无人声）
              </n-checkbox>
            </div>
          </div>

          <div class="settings-group">
            <label class="form-label">输出格式</label>
            <n-radio-group :value="outputFormat" @update:value="(val) => $emit('update:outputFormat', val)">
              <n-radio-button value="hex">
                Hex (默认)
              </n-radio-button>
              <n-radio-button value="url">
                URL (24小时有效)
              </n-radio-button>
            </n-radio-group>
          </div>

          <div class="settings-group">
            <label class="form-label">音频设置</label>
            <div class="audio-settings-grid">
              <div class="setting-item">
                <span class="setting-label">采样率</span>
                <n-select
                  :value="audioSetting.sample_rate"
                  @update:value="(val) => $emit('update:audioSetting', { ...audioSetting, sample_rate: val })"
                  :options="sampleRateOptions"
                  placeholder="采样率"
                />
              </div>
              <div class="setting-item">
                <span class="setting-label">比特率</span>
                <n-select
                  :value="audioSetting.bitrate"
                  @update:value="(val) => $emit('update:audioSetting', { ...audioSetting, bitrate: val })"
                  :options="bitrateOptions"
                  placeholder="比特率"
                />
              </div>
              <div class="setting-item">
                <span class="setting-label">格式</span>
                <n-select
                  :value="audioSetting.format"
                  @update:value="(val) => $emit('update:audioSetting', { ...audioSetting, format: val })"
                  :options="formatOptions"
                  placeholder="格式"
                />
              </div>
            </div>
            <p class="form-hint">
              可选值: 采样率 16000/24000/32000/44100 Hz, 比特率 32000/64000/128000/256000 bps, 格式 mp3/wav/pcm
            </p>
          </div>
        </div>
      </n-collapse-item>
    </n-collapse>
  </div>
</template>

<script setup lang="ts">
import { NCheckbox, NRadioGroup, NRadioButton, NSelect, NCollapse, NCollapseItem } from 'naive-ui'
import type { OutputFormat, AudioSetting } from '@/types/music'
import { SAMPLE_RATES, BITRATES, AUDIO_FORMATS } from '@/utils/constants'

defineProps<{
  stream: boolean
  outputFormat: OutputFormat
  audioSetting: AudioSetting
  aigcWatermark: boolean
  lyricsOptimizer: boolean
  isInstrumental: boolean
  model: string
}>()

defineEmits<{
  'update:stream': [value: boolean]
  'update:outputFormat': [value: OutputFormat]
  'update:audioSetting': [value: AudioSetting]
  'update:aigcWatermark': [value: boolean]
  'update:lyricsOptimizer': [value: boolean]
  'update:isInstrumental': [value: boolean]
}>()

const sampleRateOptions = SAMPLE_RATES.map((s) => ({
  label: s.label,
  value: s.value
}))

const bitrateOptions = BITRATES.map((b) => ({
  label: b.label,
  value: b.value
}))

const formatOptions = AUDIO_FORMATS.map((f) => ({
  label: f.label,
  value: f.value
}))
</script>

<style scoped>
.advanced-settings {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.collapse-header {
  font-weight: 500;
  color: var(--text-primary);
}

.settings-content {
  padding-top: 8px;
}

.settings-group {
  display: flex;
  flex-direction: column;
  gap: 8px;
  margin-bottom: 16px;
}

.settings-group:last-child {
  margin-bottom: 0;
}

.form-label {
  font-size: 13px;
  font-weight: 500;
  color: var(--text-secondary);
}

.checkbox-list {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 8px;
}

.audio-settings-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 12px;
}

.setting-item {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.setting-label {
  font-size: 12px;
  color: var(--text-tertiary);
}

.form-hint {
  font-size: 12px;
  color: var(--text-tertiary);
  margin: 4px 0 0;
}
</style>
