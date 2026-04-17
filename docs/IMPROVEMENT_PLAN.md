# AI 音乐生成器 - UI/UX 改进计划

> 版本：v0.6
> 创建时间：2025-04-17
> 基于：v0.5 版本

---

## 📋 改进概述

本次改进旨在优化现有 AI 音乐生成器的用户体验，重点改进：
1. **功能完整性**：确保所有 API 参数都有对应的 UI 控制
2. **动态交互**：根据模型类型动态显示/隐藏相关参数
3. **视觉优化**：统一设计语言，提升深色模式体验
4. **布局优化**：提高空间利用率，改进信息层级

---

## 🎯 第一阶段：功能完整性改进

### 1.1 歌词生成界面改进

#### 当前缺失参数
- ❌ **title** - 歌曲标题（文档中存在，但 UI 中可能未实现）

#### 改进方案

**文件**：`frontend/src/components/lyrics/LyricsForm.vue`

```vue
<!-- 在 prompt 输入框后添加 -->
<div class="form-group">
  <label class="form-label">歌曲标题（可选）</label>
  <n-input
    :value="title"
    @update:value="(val) => $emit('update:title', val)"
    placeholder="输入歌曲标题，生成后将保持不变"
    :maxlength="100"
    show-count
  />
</div>
```

**参数映射**：
| UI 组件 | API 参数 | 类型 | 必填 |
|---------|----------|------|------|
| 生成模式 Radio | `mode` | string | ✅ |
| 提示词 Textarea | `prompt` | string | ❌ |
| 歌曲标题 Input | `title` | string | ❌ |
| 原始歌词 Textarea | `lyrics` | string | ❌ (edit 模式) |

---

### 1.2 音乐生成界面改进

#### 当前已实现参数
- ✅ `model` - 模型选择
- ✅ `prompt` - 音乐描述
- ✅ `lyrics` - 歌词内容
- ✅ `stream` - 流式传输
- ✅ `output_format` - 输出格式
- ✅ `audio_setting` - 音频配置
- ✅ `aigc_watermark` - 水印
- ✅ `lyrics_optimizer` - 歌词优化
- ✅ `is_instrumental` - 纯音乐
- ✅ `audio_url` - 参考音频 URL
- ✅ `audio_base64` - 参考音频 Base64

#### 改进方案

**1. 动态显示/隐藏逻辑**

**文件**：`frontend/src/components/music/MusicGenerator.vue`

```vue
<script setup lang="ts">
// 新增计算属性
const isCoverModel = computed(() =>
  model.value === 'music-cover' || model.value === 'music-cover-free'
)

const requiresLyrics = computed(() => {
  if (isInstrumental.value) return false
  if (isCoverModel.value) return false
  return true
})

const requiresPrompt = computed(() => {
  if (isCoverModel.value) return true
  if (isInstrumental.value) return true
  return false
})
</script>

<template>
  <!-- 翻唱设置仅在选择翻唱模型时显示 -->
  <CardContainer v-if="isCoverModel" title="🎤 翻唱设置">
    <CoverSettings ... />
  </CardContainer>

  <!-- 歌词输入框根据条件禁用/隐藏 -->
  <div class="form-group">
    <label class="form-label">
      歌词内容
      <span v-if="requiresLyrics" class="required">*</span>
      <span v-else class="optional">(可选)</span>
    </label>
    <n-input
      :value="lyrics"
      @update:value="(val) => $emit('update:lyrics', val)"
      type="textarea"
      :rows="6"
      :disabled="isInstrumental"
      :placeholder="isInstrumental ? '纯音乐模式下无需歌词' : '输入歌词...'"
    />
  </div>
</template>
```

**2. 高级设置折叠面板**

**文件**：`frontend/src/components/music/AdvancedSettings.vue`

```vue
<template>
  <n-collapse>
    <n-collapse-item title="🔧 高级设置" name="advanced">
      <!-- 现有内容 -->
    </n-collapse-item>
  </n-collapse>
</template>
```

---

## 🎨 第二阶段：视觉优化

### 2.1 统一强调色

**文件**：`frontend/src/assets/styles/variables.css`

```css
:root {
  /* 统一强调色 - 电光蓝 */
  --primary: #007AFF;
  --primary-hover: #0051D5;
  --primary-pressed: #004BB8;
  --primary-suppl: #007AFF;

  /* 状态色 */
  --success: #34C759;
  --warning: #FF9500;
  --error: #FF3B30;
  --info: #5AC8FA;
}
```

**更新 Naive UI 主题覆盖**：

**文件**：`frontend/src/stores/settings.ts`

```typescript
const macOSTheme = computed(() => ({
  common: {
    primaryColor: '#007AFF',
    primaryColorHover: '#0051D5',
    primaryColorPressed: '#004BB8',
    primaryColorSuppl: '#007AFF',
    borderRadius: '10px',
  },
  // ... 其他配置
}))
```

### 2.2 深色模式优化（3 层色阶）

**文件**：`frontend/src/assets/styles/variables.css`

```css
/* 深色模式支持 */
@media (prefers-color-scheme: dark) {
  :root {
    /* 底层 - 最深 */
    --bg-primary: #000000;
    --bg-sidebar: #0A0A0A;

    /* 组件层 - 中等 */
    --bg-card: rgba(30, 30, 30, 0.8);
    --bg-modal: rgba(40, 40, 40, 0.95);

    /* 悬浮/输入层 - 最浅 */
    --bg-input: #2D2D2D;
    --bg-hover: rgba(45, 45, 45, 0.5);

    /* 文字色优化 */
    --text-primary: #FFFFFF;
    --text-secondary: rgba(255, 255, 255, 0.65);
    --text-tertiary: rgba(255, 255, 255, 0.45);

    /* 边框与分割线 */
    --border: rgba(255, 255, 255, 0.08);
    --border-focus: rgba(0, 122, 255, 0.3);

    /* 状态色优化（提高明度） */
    --error: #FF4D4F;
    --success: #52C41A;
    --warning: #FAAD14;
  }
}
```

### 2.3 对比度优化

**文件**：`frontend/src/assets/styles/main.css`

```css
/* 次级文本优化 */
.n-input__suffix,
.n-input__prefix,
.char-count,
.form-hint {
  color: var(--text-tertiary) !important;
}

/* 深色模式下的次级文本 */
@media (prefers-color-scheme: dark) {
  .n-input__suffix,
  .n-input__prefix,
  .char-count,
  .form-hint {
    color: rgba(255, 255, 255, 0.45) !important;
  }
}
```

---

## 📐 第三阶段：布局优化

### 3.1 模型选择器优化（2x2 栅格）

**文件**：`frontend/src/components/music/ModelSelector.vue`

```vue
<template>
  <div class="model-selector">
    <n-radio-group v-model:value="selectedModel" name="model-selector">
      <div class="model-grid">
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
                <n-tag v-else type="success" size="small">
                  免费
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

<style scoped>
.model-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 12px;
}

@media (max-width: 768px) {
  .model-grid {
    grid-template-columns: 1fr;
  }
}
</style>
```

### 3.2 可折叠卡片容器

**文件**：`frontend/src/components/common/CardContainer.vue`

```vue
<template>
  <n-collapse>
    <n-collapse-item :title="title" name="content">
      <slot />
    </n-collapse-item>
  </n-collapse>
</template>

<script setup lang="ts">
import { NCollapse, NCollapseItem } from 'naive-ui'

defineProps<{
  title: string
}>()
</script>
```

---

## 🚀 实施计划

### Week 1: 功能完整性
- [ ] 歌词生成：添加 title 参数
- [ ] 音乐生成：实现动态显示/隐藏逻辑
- [ ] 音乐生成：高级设置折叠面板
- [ ] 测试所有 API 参数映射

### Week 2: 视觉优化
- [ ] 统一强调色
- [ ] 深色模式 3 层色阶
- [ ] 对比度优化
- [ ] 更新 Naive UI 主题配置

### Week 3: 布局优化
- [ ] 模型选择器 2x2 栅格
- [ ] 可折叠卡片容器
- [ ] 移动端适配
- [ ] 整体 UI 微调

---

## 📝 API 参数完整映射表

### 歌词生成 API (POST /v1/lyrics_generation)

| API 参数 | UI 组件 | 位置 | 状态 |
|----------|---------|------|------|
| `mode` | Radio Button | LyricsForm | ✅ 已实现 |
| `prompt` | Textarea | LyricsForm | ✅ 已实现 |
| `lyrics` | Textarea (条件显示) | LyricsForm | ✅ 已实现 |
| `title` | Input | LyricsForm | 🔨 待添加 |

### 音乐生成 API (POST /v1/music_generation)

| API 参数 | UI 组件 | 位置 | 状态 |
|----------|---------|------|------|
| `model` | Radio Grid | ModelSelector | ✅ 已实现 |
| `prompt` | Textarea | MusicForm | ✅ 已实现 |
| `lyrics` | Textarea | MusicForm | ✅ 已实现 |
| `stream` | Checkbox | AdvancedSettings | ✅ 已实现 |
| `output_format` | Radio Button | AdvancedSettings | ✅ 已实现 |
| `audio_setting` | Select Group | AdvancedSettings | ✅ 已实现 |
| `aigc_watermark` | Checkbox | AdvancedSettings | ✅ 已实现 |
| `lyrics_optimizer` | Checkbox | AdvancedSettings | ✅ 已实现 |
| `is_instrumental` | Checkbox | AdvancedSettings | ✅ 已实现 |
| `audio_url` | Input | CoverSettings | ✅ 已实现 |
| `audio_base64` | Textarea + Upload | CoverSettings | ✅ 已实现 |

---

## ✅ 验收标准

1. **功能完整性**
   - 所有 API 参数都有对应的 UI 控制
   - 参数限制（长度、格式）在前端验证

2. **动态交互**
   - 翻唱模型自动显示上传区域
   - 纯音乐模式自动禁用歌词输入
   - 必填/可选状态清晰标识

3. **视觉一致性**
   - 统一的强调色应用于所有交互元素
   - 深色模式下层次分明
   - 文字对比度符合 WCAG AA 标准

4. **响应式设计**
   - 移动端（<768px）正常使用
   - 平板端（768-1024px）优化布局
   - 桌面端（>1024px）充分利用空间
