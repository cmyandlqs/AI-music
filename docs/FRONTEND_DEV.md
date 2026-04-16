# 前端开发文档 - AI 音乐生成 Web 应用

## 目录

- [项目概述](#项目概述)
- [技术栈](#技术栈)
- [项目结构](#项目结构)
- [环境配置](#环境配置)
- [组件架构](#组件架构)
- [状态管理](#状态管理)
- [API 集成](#api-集成)
- [UI 设计规范](#ui-设计规范)
- [路由设计](#路由设计)
- [测试计划](#测试计划)
- [构建部署](#构建部署)

---

## 项目概述

本项目是 AI 音乐生成 Web 应用的前端界面，采用 macOS 风格设计，提供歌词生成和音乐生成的可视化操作界面。

### 职责范围

- 用户界面展示和交互
- API 请求和数据获取
- 状态管理和本地存储
- 音频播放和可视化
- 表单验证和错误提示

### 与后端的接口契约

- **Base URL**: `http://localhost:8000/api/v1`
- **认证**: 暂无（API Key 在前端配置）
- **请求格式**: JSON
- **响应格式**: 统一的 `ApiResponse<T>` 结构

---

## 技术栈

| 组件 | 技术 | 版本 | 用途 |
|------|------|------|------|
| 框架 | Vue 3 | ^3.3.0 | 响应式框架 |
| 语言 | TypeScript | ^5.3.0 | 类型安全 |
| 构建 | Vite | ^5.0.0 | 快速开发服务器 |
| UI 组件 | Naive UI | ^2.34.0 | macOS 风格组件库 |
| 音频 | Howler.js | ^2.3.0 | 音频播放控制 |
| 状态 | Pinia | ^2.1.0 | 状态管理 |
| HTTP | Axios | ^1.6.0 | HTTP 客户端 |
| 样式 | Tailwind CSS | ^3.3.0 | 工具类 CSS |
| 工具 | VueUse | ^10.7.0 | Vue 组合式工具集 |
| 测试 | Vitest | ^1.0.0 | 单元测试 |
| 测试 | Vue Test Utils | ^2.4.0 | 组件测试 |

---

## 项目结构

```
frontend/
├── src/
│   ├── App.vue                    # 根组件
│   ├── main.ts                    # 应用入口
│   │
│   ├── assets/                    # 静态资源
│   │   ├── styles/
│   │   │   ├── main.css           # 全局样式
│   │   │   ├── macos-theme.css    # macOS 主题样式
│   │   │   └── variables.css      # CSS 变量
│   │   ├── icons/
│   │   └── images/
│   │
│   ├── components/                # 组件
│   │   ├── layout/
│   │   │   ├── AppHeader.vue      # 顶部导航栏
│   │   │   ├── AppSidebar.vue     # 侧边栏
│   │   │   └── AppLayout.vue      # 布局容器
│   │   │
│   │   ├── lyrics/
│   │   │   ├── LyricsGenerator.vue      # 歌词生成主组件
│   │   │   ├── LyricsForm.vue           # 歌词生成表单
│   │   │   ├── LyricsResult.vue         # 歌词结果展示
│   │   │   └── LyricsHistoryCard.vue    # 历史记录卡片
│   │   │
│   │   ├── music/
│   │   │   ├── MusicGenerator.vue       # 音乐生成主组件
│   │   │   ├── ModelSelector.vue        # 模型选择器
│   │   │   ├── MusicForm.vue            # 音乐生成表单
│   │   │   ├── AdvancedSettings.vue     # 高级设置面板
│   │   │   ├── CoverSettings.vue        # 翻唱设置面板
│   │   │   ├── MusicPlayer.vue          # 音频播放器
│   │   │   └── MusicHistoryCard.vue     # 历史记录卡片
│   │   │
│   │   ├── common/
│   │   │   ├── LoadingSpinner.vue       # 加载动画
│   │   │   ├── ErrorAlert.vue           # 错误提示
│   │   │   ├── CardContainer.vue        # 卡片容器
│   │   │   ├── ProgressBar.vue          # 进度条
│   │   │   └── CopyButton.vue           # 复制按钮
│   │   │
│   │   └── settings/
│   │       ├── SettingsModal.vue        # 设置弹窗
│   │       ├── ApiKeyInput.vue          # API Key 输入
│   │       └── DefaultSettings.vue      # 默认设置
│   │
│   ├── composables/               # 组合式函数
│   │   ├── useApi.ts                # API 调用
│   │   ├── useLocalStorage.ts       # 本地存储
│   │   ├── useAudioPlayer.ts        # 音频播放器
│   │   ├── useLyricsGenerator.ts    # 歌词生成逻辑
│   │   ├── useMusicGenerator.ts     # 音乐生成逻辑
│   │   └── useToast.ts              # 消息提示
│   │
│   ├── stores/                    # Pinia 状态管理
│   │   ├── index.ts
│   │   ├── app.ts                  # 应用全局状态
│   │   ├── settings.ts             # 设置状态
│   │   ├── lyrics.ts               # 歌词生成状态
│   │   ├── music.ts                # 音乐生成状态
│   │   └── history.ts              # 历史记录状态
│   │
│   ├── api/                       # API 客户端
│   │   ├── index.ts                # API 配置
│   │   ├── client.ts               # Axios 实例
│   │   ├── types.ts                # API 类型定义
│   │   ├── lyrics.ts               # 歌词 API
│   │   └── music.ts                # 音乐 API
│   │
│   ├── types/                     # TypeScript 类型
│   │   ├── index.ts
│   │   ├── api.ts                  # API 相关类型
│   │   ├── lyrics.ts               # 歌词相关类型
│   │   ├── music.ts                # 音乐相关类型
│   │   └── common.ts               # 通用类型
│   │
│   ├── utils/                     # 工具函数
│   │   ├── validators.ts           # 验证函数
│   │   ├── formatters.ts           # 格式化函数
│   │   ├── constants.ts            # 常量
│   │   └── helpers.ts              # 辅助函数
│   │
│   ├── router/                    # 路由配置
│   │   ├── index.ts
│   │   └── routes.ts
│   │
│   └── views/                     # 页面视图
│       ├── LyricsView.vue         # 歌词生成页面
│       ├── MusicView.vue          # 音乐生成页面
│       ├── HistoryView.vue        # 历史记录页面
│       └── SettingsView.vue       # 设置页面
│
├── tests/                         # 测试目录
│   ├── unit/                      # 单元测试
│   │   ├── components/
│   │   ├── composables/
│   │   └── utils/
│   ├── e2e/                       # E2E 测试
│   │   ├── lyrics.spec.ts
│   │   └── music.spec.ts
│   └── setup.ts                   # 测试配置
│
├── public/                        # 公共资源
│   └── favicon.ico
│
├── index.html
├── vite.config.ts                 # Vite 配置
├── tailwind.config.js             # Tailwind 配置
├── tsconfig.json                  # TypeScript 配置
├── package.json
└── README.md
```

---

## 环境配置

### package.json

```json
{
  "name": "ai-music-frontend",
  "version": "1.0.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "vue-tsc && vite build",
    "preview": "vite preview",
    "test": "vitest",
    "test:ui": "vitest --ui",
    "test:e2e": "playwright test",
    "lint": "eslint . --ext .vue,.ts",
    "format": "prettier --write \"src/**/*.{vue,ts}\""
  },
  "dependencies": {
    "vue": "^3.3.8",
    "vue-router": "^4.2.5",
    "pinia": "^2.1.7",
    "naive-ui": "^2.34.4",
    "howler": "^2.3.0",
    "axios": "^1.6.2",
    "@vueuse/core": "^10.7.0"
  },
  "devDependencies": {
    "@vitejs/plugin-vue": "^4.5.0",
    "vite": "^5.0.2",
    "vue-tsc": "^1.8.25",
    "typescript": "^5.3.3",
    "tailwindcss": "^3.3.6",
    "autoprefixer": "^10.4.16",
    "postcss": "^8.4.32",
    "vitest": "^1.0.4",
    "@vue/test-utils": "^2.4.2",
    "@playwright/test": "^1.40.1",
    "eslint": "^8.55.0",
    "prettier": "^3.1.1"
  }
}
```

### 环境变量

创建 `.env.development` 和 `.env.production`：

```bash
# .env.development
VITE_API_BASE_URL=http://localhost:8000/api/v1
VITE_APP_NAME=AI Music Generator
VITE_APP_VERSION=1.0.0

# .env.production
VITE_API_BASE_URL=https://api.example.com/api/v1
VITE_APP_NAME=AI Music Generator
VITE_APP_VERSION=1.0.0
```

### vite.config.ts

```typescript
import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
import path from 'path'

export default defineConfig({
  plugins: [vue()],
  resolve: {
    alias: {
      '@': path.resolve(__dirname, './src')
    }
  },
  server: {
    port: 5173,
    proxy: {
      '/api': {
        target: 'http://localhost:8000',
        changeOrigin: true
      }
    }
  },
  build: {
    outDir: 'dist',
    sourcemap: true,
    rollupOptions: {
      output: {
        manualChunks: {
          'naive-ui': ['naive-ui'],
          'vendor': ['vue', 'vue-router', 'pinia']
        }
      }
    }
  }
})
```

---

## 组件架构

### 组件层次结构

```
App.vue
└── AppLayout
    ├── AppHeader
    └── AppSidebar + Main Content
        ├── LyricsView
        │   └── LyricsGenerator
        │       ├── LyricsForm
        │       └── LyricsResult
        │
        ├── MusicView
        │   └── MusicGenerator
        │       ├── ModelSelector
        │       ├── MusicForm
        │       ├── AdvancedSettings
        │       ├── CoverSettings
        │       └── MusicPlayer
        │
        ├── HistoryView
        │   ├── LyricsHistoryCard
        │   └── MusicHistoryCard
        │
        └── SettingsView
            └── SettingsModal
```

### 核心组件详解

#### 1. AppLayout.vue - 布局容器

```vue
<template>
  <n-config-provider :theme="macOSTheme" :locale="zhCN" :date-locale="dateZhCN">
    <n-layout has-sider class="app-layout">
      <!-- 侧边栏 -->
      <AppSidebar />

      <!-- 主内容区 -->
      <n-layout>
        <AppHeader />
        <n-layout-content content-style="padding: 24px;">
          <router-view />
        </n-layout-content>
      </n-layout>
    </n-layout>
  </n-config-provider>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { NConfigProvider, NLayout, NLayoutContent } from 'naive-ui'
import { zhCN, dateZhCN } from 'naive-ui'
import AppHeader from '@/components/layout/AppHeader.vue'
import AppSidebar from '@/components/layout/AppSidebar.vue'
import { useSettingsStore } from '@/stores/settings'

const settingsStore = useSettingsStore()
const macOSTheme = computed(() => settingsStore.macOSTheme)
</script>

<style scoped>
.app-layout {
  height: 100vh;
  background: var(--bg-primary);
}
</style>
```

#### 2. LyricsGenerator.vue - 歌词生成组件

```vue
<template>
  <div class="lyrics-generator">
    <CardContainer title="🎵 歌词生成">
      <!-- 歌词生成表单 -->
      <LyricsForm
        v-model:mode="form.mode"
        v-model:prompt="form.prompt"
        v-model:lyrics="form.lyrics"
        v-model:title="form.title"
        :loading="loading"
        @generate="handleGenerate"
      />

      <!-- 生成结果 -->
      <LyricsResult
        v-if="result"
        :result="result"
        @copy="handleCopy"
        @use-for-music="handleUseForMusic"
      />
    </CardContainer>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import CardContainer from '@/components/common/CardContainer.vue'
import LyricsForm from '@/components/lyrics/LyricsForm.vue'
import LyricsResult from '@/components/lyrics/LyricsResult.vue'
import { useLyricsGenerator } from '@/composables/useLyricsGenerator'
import { useToast } from '@/composables/useToast'

const router = useRouter()
const toast = useToast()

const {
  form,
  result,
  loading,
  error,
  generate
} = useLyricsGenerator()

const handleGenerate = async () => {
  await generate()
  if (error.value) {
    toast.error(error.value)
  } else {
    toast.success('歌词生成成功！')
  }
}

const handleCopy = async () => {
  await navigator.clipboard.writeText(result.value!.lyrics)
  toast.success('已复制到剪贴板')
}

const handleUseForMusic = () => {
  // 导航到音乐生成页面并传递歌词
  router.push({
    name: 'music',
    query: { lyrics: result.value!.lyrics }
  })
}
</script>
```

#### 3. MusicPlayer.vue - 音频播放器组件

```vue
<template>
  <div class="music-player macos-card">
    <!-- 进度条 -->
    <div class="progress-container" ref="progressRef" @click="handleSeek">
      <div class="progress-bar" :style="{ width: progress + '%' }">
        <div class="progress-thumb"></div>
      </div>
    </div>

    <!-- 时间显示 -->
    <div class="time-display">
      <span class="current-time">{{ formatTime(currentTime) }}</span>
      <span class="duration">{{ formatTime(duration) }}</span>
    </div>

    <!-- 控制按钮 -->
    <div class="controls">
      <button @click="handleTogglePlay" class="play-btn">
        <span v-if="isPlaying">⏸</span>
        <span v-else>▶️</span>
      </button>
      <button @click="handleDownload" class="download-btn" title="下载">
        💾
      </button>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, onUnmounted, watch } from 'vue'
import { Howl } from 'howler'
import type { MusicGenerateResponse } from '@/types/music'

interface Props {
  audioData: string
  filename?: string
}

const props = withDefaults(defineProps<Props>(), {
  filename: 'output.mp3'
})

const emit = defineEmits<{
  ended: []
}>()

// 播放器状态
const sound = ref<Howl>()
const isPlaying = ref(false)
const progress = ref(0)
const currentTime = ref(0)
const duration = ref(0)
const progressRef = ref<HTMLElement>()

// 格式化时间
const formatTime = (seconds: number): string => {
  const mins = Math.floor(seconds / 60)
  const secs = Math.floor(seconds % 60)
  return `${mins}:${secs.toString().padStart(2, '0')}`
}

// 初始化音频
const initAudio = () => {
  // 将 hex 数据转换为 Blob URL
  const audioBlob = hexToBlob(props.audioData)
  const audioUrl = URL.createObjectURL(audioBlob)

  sound.value = new Howl({
    src: [audioUrl],
    html5: true,
    onplay: () => {
      isPlaying.value = true
      updateProgress()
    },
    onpause: () => {
      isPlaying.value = false
    },
    onend: () => {
      isPlaying.value = false
      emit('ended')
    }
  })

  // 获取时长
  sound.value.once('load', () => {
    duration.value = sound.value!.duration()
  })
}

// Hex 转 Blob
const hexToBlob = (hex: string): Blob => {
  const bytes = new Uint8Array(hex.length / 2)
  for (let i = 0; i < bytes.length; i++) {
    bytes[i] = parseInt(hex.substr(i * 2, 2), 16)
  }
  return new Blob([bytes], { type: 'audio/mpeg' })
}

// 更新进度
const updateProgress = () => {
  if (!isPlaying.value) return

  const seek = sound.value!.seek() as number
  currentTime.value = seek
  progress.value = (seek / duration.value) * 100

  requestAnimationFrame(updateProgress)
}

// 播放/暂停
const handleTogglePlay = () => {
  if (isPlaying.value) {
    sound.value?.pause()
  } else {
    sound.value?.play()
  }
}

// 进度拖拽
const handleSeek = (e: MouseEvent) => {
  const rect = progressRef.value!.getBoundingClientRect()
  const percent = (e.clientX - rect.left) / rect.width
  sound.value?.seek(duration.value * percent)
}

// 下载
const handleDownload = () => {
  const blob = hexToBlob(props.audioData)
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = props.filename
  a.click()
  URL.revokeObjectURL(url)
}

// 监听 audioData 变化
watch(() => props.audioData, () => {
  sound.value?.unload()
  initAudio()
})

onMounted(() => {
  initAudio()
})

onUnmounted(() => {
  sound.value?.unload()
})
</script>

<style scoped>
.music-player {
  padding: 20px;
  background: var(--bg-card);
  border-radius: 12px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
  backdrop-filter: blur(20px);
}

.progress-container {
  height: 4px;
  background: rgba(0, 0, 0, 0.1);
  border-radius: 2px;
  cursor: pointer;
  margin-bottom: 12px;
}

.progress-bar {
  height: 100%;
  background: linear-gradient(90deg, #007AFF, #5AC8FA);
  border-radius: 2px;
  position: relative;
  transition: width 0.1s linear;
}

.progress-thumb {
  width: 12px;
  height: 12px;
  background: white;
  border-radius: 50%;
  box-shadow: 0 1px 4px rgba(0, 0, 0, 0.2);
  position: absolute;
  right: -6px;
  top: -4px;
}

.time-display {
  display: flex;
  justify-content: space-between;
  font-size: 12px;
  color: var(--text-secondary);
  margin-bottom: 16px;
}

.controls {
  display: flex;
  align-items: center;
  gap: 12px;
}

.play-btn {
  width: 48px;
  height: 48px;
  border-radius: 50%;
  background: #007AFF;
  border: none;
  color: white;
  font-size: 20px;
  cursor: pointer;
  transition: transform 0.2s;
}

.play-btn:hover {
  transform: scale(1.05);
}

.play-btn:active {
  transform: scale(0.95);
}

.download-btn {
  padding: 8px 16px;
  border-radius: 8px;
  border: none;
  background: rgba(0, 122, 255, 0.1);
  color: #007AFF;
  cursor: pointer;
  transition: background 0.2s;
}

.download-btn:hover {
  background: rgba(0, 122, 255, 0.2);
}
</style>
```

---

## 状态管理

### Pinia Stores 结构

#### stores/index.ts

```typescript
import { createPinia } from 'pinia'

const pinia = createPinia()

export default pinia
export * from './app'
export * from './settings'
export * from './lyrics'
export * from './music'
export * from './history'
```

#### stores/settings.ts - 设置状态

```typescript
import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { useLocalStorage } from '@vueuse/core'

export const useSettingsStore = defineStore('settings', () => {
  // API Key
  const apiKey = useLocalStorage('ai-music-api-key', '')

  // 默认设置
  const defaultModel = useLocalStorage('ai-music-default-model', 'music-2.6-free')
  const defaultSampleRate = useLocalStorage('ai-music-sample-rate', 44100)
  const defaultBitrate = useLocalStorage('ai-music-bitrate', 256000)
  const requestTimeout = useLocalStorage('ai-music-timeout', 120)

  // macOS 主题配置
  const macOSTheme = computed(() => ({
    common: {
      primaryColor: '#007AFF',
      primaryColorHover: '#0051D5',
      primaryColorPressed: '#004BB8',
      primaryColorSuppl: '#007AFF',
      borderRadius: '10px',
      boxShadow: '0 2px 8px rgba(0,0,0,0.08)'
    },
    Button: {
      borderRadiusSmall: '8px',
      borderRadiusMedium: '10px',
      borderRadiusLarge: '12px'
    },
    Input: {
      borderRadius: '8px'
    },
    Card: {
      borderRadius: '12px'
    },
    Switch: {
      railColor: '#E5E5EA'
    }
  }))

  // 重置设置
  const resetSettings = () => {
    apiKey.value = ''
    defaultModel.value = 'music-2.6-free'
    defaultSampleRate.value = 44100
    defaultBitrate.value = 256000
    requestTimeout.value = 120
  }

  return {
    apiKey,
    defaultModel,
    defaultSampleRate,
    defaultBitrate,
    requestTimeout,
    macOSTheme,
    resetSettings
  }
})
```

#### stores/lyrics.ts - 歌词生成状态

```typescript
import { defineStore } from 'pinia'
import { ref } from 'vue'
import type { LyricsGenerateResponse } from '@/types/lyrics'

export const useLyricsStore = defineStore('lyrics', () => {
  // 当前生成的歌词
  const currentResult = ref<LyricsGenerateResponse | null>(null)

  // 生成历史
  const history = ref<LyricsGenerateResponse[]>([])

  // 添加到历史
  const addToHistory = (result: LyricsGenerateResponse) => {
    history.value.unshift({
      ...result,
      createdAt: new Date().toISOString()
    })
    // 限制历史记录数量
    if (history.value.length > 50) {
      history.value = history.value.slice(0, 50)
    }
  }

  // 清除历史
  const clearHistory = () => {
    history.value = []
  }

  // 设置当前结果
  const setCurrentResult = (result: LyricsGenerateResponse) => {
    currentResult.value = result
  }

  return {
    currentResult,
    history,
    addToHistory,
    clearHistory,
    setCurrentResult
  }
})
```

#### stores/music.ts - 音乐生成状态

```typescript
import { defineStore } from 'pinia'
import { ref } from 'vue'
import type { MusicGenerateRequest, MusicGenerateResponse } from '@/types/music'

export const useMusicStore = defineStore('music', () => {
  // 当前请求参数
  const currentRequest = ref<MusicGenerateRequest | null>(null)

  // 当前生成的音乐
  const currentResult = ref<MusicGenerateResponse | null>(null)

  // 生成历史
  const history = ref<MusicGenerateResponse[]>([])

  // 正在生成
  const isGenerating = ref(false)

  // 添加到历史
  const addToHistory = (result: MusicGenerateResponse) => {
    history.value.unshift({
      ...result,
      createdAt: new Date().toISOString()
    })
    if (history.value.length > 20) {
      history.value = history.value.slice(0, 20)
    }
  }

  // 清除历史
  const clearHistory = () => {
    history.value = []
  }

  return {
    currentRequest,
    currentResult,
    history,
    isGenerating,
    addToHistory,
    clearHistory
  }
})
```

---

## API 集成

### API 客户端配置 (api/client.ts)

```typescript
import axios, { AxiosError, AxiosInstance } from 'axios'
import type { ApiResponse } from '@/types/api'

const baseURL = import.meta.env.VITE_API_BASE_URL || '/api/v1'

const client: AxiosInstance = axios.create({
  baseURL,
  timeout: 120000, // 2分钟
  headers: {
    'Content-Type': 'application/json'
  }
})

// 请求拦截器
client.interceptors.request.use(
  (config) => {
    // 可以在这里添加认证信息等
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

// 响应拦截器
client.interceptors.response.use(
  (response) => {
    return response.data
  },
  (error: AxiosError<ApiResponse<never>>) => {
    const errorMessage = error.response?.data?.message || error.message
    const errorCode = error.response?.data?.error?.code || 'NETWORK_ERROR'

    return Promise.reject({
      message: errorMessage,
      code: errorCode,
      originalError: error
    })
  }
)

export default client
```

### API 类型定义 (api/types.ts)

```typescript
import type { LyricsGenerateRequest, LyricsGenerateResponse } from '@/types/lyrics'
import type { MusicGenerateRequest, MusicGenerateResponse } from '@/types/music'
import type { HealthResponse } from '@/types/common'

export interface ApiClient {
  // 健康检查
  getHealth(): Promise<HealthResponse>

  // 歌词生成
  generateLyrics(request: LyricsGenerateRequest): Promise<LyricsGenerateResponse>

  // 音乐生成
  generateMusic(request: MusicGenerateRequest): Promise<MusicGenerateResponse>
}
```

### 歌词 API (api/lyrics.ts)

```typescript
import client from './client'
import type { LyricsGenerateRequest, LyricsGenerateResponse } from '@/types/lyrics'

export const lyricsApi = {
  /**
   * 生成歌词
   */
  generate: async (request: LyricsGenerateRequest): Promise<LyricsGenerateResponse> => {
    const response = await client.post<LyricsGenerateResponse>(
      '/lyrics/generate',
      request
    )
    return response.data
  }
}
```

### 音乐 API (api/music.ts)

```typescript
import client from './client'
import type { MusicGenerateRequest, MusicGenerateResponse } from '@/types/music'

export const musicApi = {
  /**
   * 生成音乐
   */
  generate: async (request: MusicGenerateRequest): Promise<MusicGenerateResponse> => {
    const response = await client.post<MusicGenerateResponse>(
      '/music/generate',
      request
    )
    return response.data
  },

  /**
   * 转换 Hex 音频为 MP3 下载
   */
  convertToMp3: async (hexData: string, filename = 'output.mp3'): Promise<Blob> => {
    const response = await client.post<Blob>(
      '/audio/convert/hex-to-mp3',
      { hex_data: hexData, filename },
      { responseType: 'blob' }
    )
    return response.data
  }
}
```

---

## UI 设计规范

### CSS 变量 (assets/styles/variables.css)

```css
:root {
  /* macOS Blue */
  --primary: #007AFF;
  --primary-hover: #0051D5;
  --primary-pressed: #004BB8;
  --primary-suppl: #007AFF;

  /* 背景色 */
  --bg-primary: #F5F5F7;
  --bg-card: rgba(255, 255, 255, 0.8);
  --bg-sidebar: rgba(245, 245, 247, 0.9);
  --bg-modal: rgba(255, 255, 255, 0.95);

  /* 文字色 */
  --text-primary: #1D1D1F;
  --text-secondary: #86868B;
  --text-tertiary: #AEAEB2;

  /* 边框色 */
  --border: rgba(0, 0, 0, 0.08);
  --border-focus: rgba(0, 122, 255, 0.3);

  /* 功能色 */
  --success: #34C759;
  --warning: #FF9500;
  --error: #FF3B30;
  --info: #5AC8FA;

  /* 圆角 */
  --radius-sm: 8px;
  --radius-md: 10px;
  --radius-lg: 12px;
  --radius-xl: 16px;

  /* 阴影 */
  --shadow-sm: 0 1px 4px rgba(0, 0, 0, 0.05);
  --shadow-md: 0 2px 8px rgba(0, 0, 0, 0.08);
  --shadow-lg: 0 4px 16px rgba(0, 0, 0, 0.12);

  /* 毛玻璃效果 */
  --blur-strength: 20px;
}

/* 暗色模式支持 */
@media (prefers-color-scheme: dark) {
  :root {
    --bg-primary: #1D1D1F;
    --bg-card: rgba(40, 40, 42, 0.8);
    --bg-sidebar: rgba(30, 30, 32, 0.9);
    --bg-modal: rgba(40, 40, 42, 0.95);

    --text-primary: #F5F5F7;
    --text-secondary: #AEAEB2;
    --text-tertiary: #86868B;

    --border: rgba(255, 255, 255, 0.1);
  }
}
```

### macOS 主题样式 (assets/styles/macos-theme.css)

```css
/* macOS 风格卡片 */
.macos-card {
  background: var(--bg-card);
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-md);
  backdrop-filter: blur(var(--blur-strength));
  border: 1px solid var(--border);
  transition: box-shadow 0.2s ease;
}

.macos-card:hover {
  box-shadow: var(--shadow-lg);
}

/* macOS 风格输入框 */
.macos-input {
  border-radius: var(--radius-sm);
  border: 1px solid var(--border);
  padding: 8px 12px;
  font-size: 14px;
  transition: all 0.2s;
}

.macos-input:focus {
  outline: none;
  border-color: var(--primary);
  box-shadow: 0 0 0 3px rgba(0, 122, 255, 0.1);
}

/* macOS 风格按钮 */
.macos-button {
  border-radius: var(--radius-md);
  padding: 8px 16px;
  font-size: 14px;
  font-weight: 500;
  transition: all 0.2s;
  cursor: pointer;
}

.macos-button-primary {
  background: var(--primary);
  color: white;
  border: none;
}

.macos-button-primary:hover {
  background: var(--primary-hover);
  transform: scale(1.02);
}

.macos-button-primary:active {
  background: var(--primary-pressed);
  transform: scale(0.98);
}

.macos-button-secondary {
  background: rgba(0, 122, 255, 0.1);
  color: var(--primary);
  border: none;
}

.macos-button-secondary:hover {
  background: rgba(0, 122, 255, 0.2);
}

/* macOS 风格开关 */
.macos-switch {
  /* Naive UI Switch 配置 */
}

/* macOS 风格进度条 */
.macos-progress {
  height: 4px;
  background: rgba(0, 0, 0, 0.1);
  border-radius: 2px;
  overflow: hidden;
}

.macos-progress-bar {
  height: 100%;
  background: linear-gradient(90deg, var(--primary), var(--info));
  transition: width 0.3s ease;
}

/* macOS 风格滚动条 */
::-webkit-scrollbar {
  width: 8px;
  height: 8px;
}

::-webkit-scrollbar-track {
  background: transparent;
}

::-webkit-scrollbar-thumb {
  background: rgba(0, 0, 0, 0.2);
  border-radius: 4px;
}

::-webkit-scrollbar-thumb:hover {
  background: rgba(0, 0, 0, 0.3);
}

/* macOS 风格模态框 */
.macos-modal {
  background: var(--bg-modal);
  backdrop-filter: blur(var(--blur-strength));
  border-radius: var(--radius-xl);
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.2);
}

/* macOS 风格侧边栏 */
.macos-sidebar {
  background: var(--bg-sidebar);
  backdrop-filter: blur(var(--blur-strength));
  border-right: 1px solid var(--border);
}

/* macOS 风格标签页 */
.macos-tabs {
  background: var(--bg-card);
  border-radius: var(--radius-md);
  padding: 4px;
}

.macos-tab {
  padding: 6px 16px;
  border-radius: var(--radius-sm);
  transition: all 0.2s;
}

.macos-tab-active {
  background: var(--primary);
  color: white;
}

.macos-tab-inactive {
  color: var(--text-secondary);
}

.macos-tab-inactive:hover {
  background: rgba(0, 122, 255, 0.1);
}
```

### Tailwind 配置扩展

```javascript
// tailwind.config.js
export default {
  content: [
    './index.html',
    './src/**/*.{vue,js,ts,jsx,tsx}'
  ],
  theme: {
    extend: {
      colors: {
        primary: {
          DEFAULT: '#007AFF',
          hover: '#0051D5',
          pressed: '#004BB8'
        },
        macos: {
          bg: {
            primary: '#F5F5F7',
            card: 'rgba(255, 255, 255, 0.8)',
            sidebar: 'rgba(245, 245, 247, 0.9)'
          },
          text: {
            primary: '#1D1D1F',
            secondary: '#86868B',
            tertiary: '#AEAEB2'
          },
          border: 'rgba(0, 0, 0, 0.08)'
        }
      },
      borderRadius: {
        'macos-sm': '8px',
        'macos-md': '10px',
        'macos-lg': '12px',
        'macos-xl': '16px'
      },
      boxShadow: {
        'macos-sm': '0 1px 4px rgba(0, 0, 0, 0.05)',
        'macos-md': '0 2px 8px rgba(0, 0, 0, 0.08)',
        'macos-lg': '0 4px 16px rgba(0, 0, 0, 0.12)'
      },
      backdropBlur: {
        'macos': '20px'
      }
    }
  },
  plugins: []
}
```

---

## 路由设计

### 路由配置 (router/routes.ts)

```typescript
import type { RouteRecordRaw } from 'vue-router'

const routes: RouteRecordRaw[] = [
  {
    path: '/',
    name: 'home',
    redirect: '/lyrics'
  },
  {
    path: '/lyrics',
    name: 'lyrics',
    component: () => import('@/views/LyricsView.vue'),
    meta: {
      title: '歌词生成',
      icon: '🎵'
    }
  },
  {
    path: '/music',
    name: 'music',
    component: () => import('@/views/MusicView.vue'),
    meta: {
      title: '音乐生成',
      icon: '🎹'
    }
  },
  {
    path: '/history',
    name: 'history',
    component: () => import('@/views/HistoryView.vue'),
    meta: {
      title: '历史记录',
      icon: '📚'
    }
  },
  {
    path: '/settings',
    name: 'settings',
    component: () => import('@/views/SettingsView.vue'),
    meta: {
      title: '设置',
      icon: '⚙️'
    }
  }
]

export default routes
```

### 路由守卫

```typescript
// router/index.ts
import { createRouter, createWebHistory } from 'vue-router'
import routes from './routes'

const router = createRouter({
  history: createWebHistory(),
  routes
})

// 全局前置守卫
router.beforeEach((to, from, next) => {
  // 设置页面标题
  document.title = `${to.meta.title || 'AI Music Generator'} - AI 音乐生成器`

  // 检查 API Key
  const apiKey = localStorage.getItem('ai-music-api-key')
  if (to.name !== 'settings' && !apiKey) {
    // 如果没有配置 API Key，重定向到设置页
    next({ name: 'settings' })
  } else {
    next()
  }
})

export default router
```

---

## 测试计划

### 单元测试

#### 组件测试示例 (tests/unit/components/LyricsForm.spec.ts)

```typescript
import { describe, it, expect, vi } from 'vitest'
import { mount } from '@vue/test-utils'
import LyricsForm from '@/components/lyrics/LyricsForm.vue'

describe('LyricsForm', () => {
  it('renders form fields correctly', () => {
    const wrapper = mount(LyricsForm, {
      props: {
        mode: 'write_full_song',
        prompt: '',
        lyrics: '',
        title: '',
        loading: false
      }
    })

    expect(wrapper.find('[data-testid="mode-select"]').exists()).toBe(true)
    expect(wrapper.find('[data-testid="prompt-input"]').exists()).toBe(true)
    expect(wrapper.find('[data-testid="generate-button"]').exists()).toBe(true)
  })

  it('emits generate event with correct payload', async () => {
    const wrapper = mount(LyricsForm, {
      props: {
        mode: 'write_full_song',
        prompt: 'A test song',
        lyrics: '',
        title: 'Test Title',
        loading: false
      }
    })

    await wrapper.find('[data-testid="generate-button"]').trigger('click')

    expect(wrapper.emitted('generate')).toBeTruthy()
    expect(wrapper.emitted('generate')![0]).toEqual([
      {
        mode: 'write_full_song',
        prompt: 'A test song',
        lyrics: '',
        title: 'Test Title'
      }
    ])
  })

  it('disables form when loading', () => {
    const wrapper = mount(LyricsForm, {
      props: {
        mode: 'write_full_song',
        prompt: '',
        lyrics: '',
        title: '',
        loading: true
      }
    })

    const generateBtn = wrapper.find('[data-testid="generate-button"]')
    expect(generateBtn.attributes('disabled')).toBeDefined()
  })
})
```

#### Composable 测试示例 (tests/unit/composables/useLyricsGenerator.spec.ts)

```typescript
import { describe, it, expect, vi, beforeEach } from 'vitest'
import { useLyricsGenerator } from '@/composables/useLyricsGenerator'
import { lyricsApi } from '@/api/lyrics'

// Mock API
vi.mock('@/api/lyrics', () => ({
  lyricsApi: {
    generate: vi.fn()
  }
}))

describe('useLyricsGenerator', () => {
  beforeEach(() => {
    vi.clearAllMocks()
  })

  it('generates lyrics successfully', async () => {
    const mockResponse = {
      song_title: 'Test Song',
      style_tags: 'Pop',
      lyrics: '[Verse]\nTest lyrics'
    }

    vi.mocked(lyricsApi.generate).mockResolvedValue(mockResponse)

    const { form, generate, result, error } = useLyricsGenerator()

    form.value = {
      mode: 'write_full_song',
      prompt: 'A test song',
      lyrics: '',
      title: ''
    }

    await generate()

    expect(lyricsApi.generate).toHaveBeenCalledWith({
      mode: 'write_full_song',
      prompt: 'A test song'
    })

    expect(result.value).toEqual(mockResponse)
    expect(error.value).toBeNull()
  })

  it('handles API errors', async () => {
    vi.mocked(lyricsApi.generate).mockRejectedValue({
      message: 'API Error',
      code: 'API_ERROR'
    })

    const { generate, result, error } = useLyricsGenerator()

    await generate()

    expect(result.value).toBeNull()
    expect(error.value).toBe('API Error')
  })
})
```

### E2E 测试

#### E2E 测试示例 (tests/e2e/lyrics.spec.ts)

```typescript
import { test, expect } from '@playwright/test'

test.describe('Lyrics Generation Flow', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('/')
  })

  test('should generate lyrics successfully', async ({ page }) => {
    // 配置 API Key
    await page.fill('[data-testid="api-key-input"]', 'test-api-key')
    await page.click('[data-testid="save-settings-btn"]')

    // 导航到歌词生成页面
    await page.click('[data-testid="nav-lyrics"]')

    // 填写表单
    await page.fill('[data-testid="prompt-input"]', 'A happy summer song')

    // 提交表单
    await page.click('[data-testid="generate-button"]')

    // 等待结果
    await expect(page.locator('[data-testid="lyrics-result"]')).toBeVisible()

    // 验证结果
    const lyricsText = await page.textContent('[data-testid="lyrics-content"]')
    expect(lyricsText).toContain('[Verse]')
  })

  test('should show validation error for empty prompt', async ({ page }) => {
    await page.click('[data-testid="nav-lyrics"]')
    await page.click('[data-testid="generate-button"]')

    await expect(page.locator('[data-testid="error-message"]')).toBeVisible()
    await expect(page.locator('[data-testid="error-message"]')).toContainText('prompt is required')
  })

  test('should copy lyrics to clipboard', async ({ page }) => {
    // ... 前置步骤生成歌词

    await page.click('[data-testid="copy-lyrics-btn"]')

    // 验证剪贴板（需要浏览器权限）
    const clipboardText = await page.evaluate(() => navigator.clipboard.readText())
    expect(clipboardText).toContain('[Verse]')
  })
})
```

### 测试覆盖率目标

| 类型 | 目标覆盖率 | 工具 |
|------|-----------|------|
| 组件测试 | 80% | Vitest + Vue Test Utils |
| Composable 测试 | 90% | Vitest |
| 工具函数测试 | 95% | Vitest |
| E2E 测试 | 核心流程 100% | Playwright |

### 运行测试

```bash
# 单元测试
npm run test

# 测试 UI
npm run test:ui

# E2E 测试
npm run test:e2e

# 生成覆盖率报告
npm run test -- --coverage
```

---

## 构建部署

### 开发环境

```bash
# 安装依赖
npm install

# 启动开发服务器
npm run dev

# 访问
open http://localhost:5173
```

### 生产构建

```bash
# 构建
npm run build

# 预览构建结果
npm run preview
```

### Docker 部署

```dockerfile
# Dockerfile
FROM node:20-alpine as build

WORKDIR /app

COPY package*.json ./
RUN npm ci

COPY . .
RUN npm run build

# 生产镜像
FROM nginx:alpine

COPY --from=build /app/dist /usr/share/nginx/html
COPY nginx.conf /etc/nginx/conf.d/default.conf

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
```

```nginx
# nginx.conf
server {
    listen 80;
    server_name localhost;
    root /usr/share/nginx/html;
    index index.html;

    location / {
        try_files $uri $uri/ /index.html;
    }

    location /api {
        proxy_pass http://backend:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    gzip on;
    gzip_types text/plain text/css application/json application/javascript text/xml application/xml;
}
```

### 环境变量检查清单

部署前确保配置以下环境变量：

```bash
# 本地开发 (.env.development)
VITE_API_BASE_URL=http://localhost:8000/api/v1

# Zeabur 生产环境
VITE_API_BASE_URL=https://your-backend.zeabur.app/api/v1
VITE_APP_NAME=AI Music Generator
VITE_APP_VERSION=1.0.0
```

### Zeabur 部署

#### 为什么选择 Zeabur？

Zeabur 是一个现代化的 PaaS 平台，支持前端静态站点托管，非常适合个人项目和小型应用。

**优势：**
- 免费额度充足，适合个人使用
- 支持从 GitHub 自动部署
- 自动 HTTPS 和 CDN
- 全球加速访问
- 与后端服务协同部署

#### 部署前准备

1. **更新 API Base URL**

修改 `.env.production`：
```bash
VITE_API_BASE_URL=https://your-backend.zeabur.app/api/v1
VITE_APP_NAME=AI Music Generator
VITE_APP_VERSION=1.0.0
```

2. **代码推送到 GitHub**

```bash
git add .
git commit -m "chore: prepare frontend for zeabur deployment"
git push origin main
```

#### 部署步骤

1. **在项目中添加前端服务**

如果已经创建了后端项目，在同一个 Zeabur 项目中添加前端服务

2. **添加前端服务**

选择 "Git" → 选择同一个 GitHub 仓库 → 选择 `frontend` 目录

3. **配置服务**

```yaml
# Zeabur 会自动检测配置，或手动设置：
Service Type: Static Site (Vite)
Build Command: npm run build
Output Directory: dist
```

4. **环境变量配置**

Zeabur 会自动读取 `.env.production` 文件，或在控制台手动配置

5. **部署**

点击 "Deploy" 开始部署

6. **获取部署地址**

部署完成后，Zeabur 会提供一个公网访问地址，如：
```
https://your-frontend.zeabur.app
```

#### 本地开发 vs 云端部署

| 对比项 | 本地运行 | Zeabur 部署 |
|--------|----------|-------------|
| 成本 | 免费 | 免费额度内 |
| 访问性 | 仅本机 | 公网访问 |
| 用途 | 开发调试 | 分享给朋友使用 |
| 启动方式 | `npm run dev` | 自动部署，无需手动启动 |

#### 本地开发运行

开发阶段直接在本地运行即可：

```bash
# 进入前端目录
cd frontend

# 安装依赖
npm install

# 配置环境变量（如果需要）
cp .env.development.example .env.development

# 启动开发服务器
npm run dev

# 访问应用
open http://localhost:5173
```

---

## 开发规范

### 代码风格

```bash
# 格式化代码
npm run format

# Lint 检查
npm run lint
```

### 组件命名规范

- **单文件组件**: PascalCase (如 `LyricsForm.vue`)
- **组合式函数**: camelCase with `use` prefix (如 `useLyricsGenerator`)
- **类型定义**: PascalCase (如 `LyricsGenerateRequest`)

### Git 提交规范

```
feat(frontend): add lyrics generator component
fix(frontend): resolve audio player seeking issue
docs(frontend): update API integration guide
refactor(frontend): extract common components
test(frontend): add unit tests for useToast
style(frontend): format code with prettier
```

---

## 附录

### 常见问题

**Q: 如何调试音频播放问题？**

A: 使用浏览器开发者工具的 Network 面板检查音频加载，使用 Console 查看错误信息。

**Q: 如何处理大量历史记录？**

A: 使用虚拟滚动技术（如 `vue-virtual-scroller`）优化长列表性能。

**Q: 如何实现主题切换？**

A: 使用 CSS 变量和 Pinia store 实现动态主题切换。

### 性能优化建议

1. **路由懒加载**: 使用 `import()` 动态导入组件
2. **音频预加载**: 使用 Howler.js 的 `preload` 选项
3. **防抖/节流**: 对频繁操作（如输入）使用防抖
4. **虚拟滚动**: 长列表使用虚拟滚动
5. **代码分割**: 使用 Vite 的 manualChunks 配置

### 浏览器兼容性

| 浏览器 | 最低版本 |
|--------|----------|
| Chrome | 90+ |
| Firefox | 88+ |
| Safari | 14+ |
| Edge | 90+ |

### 依赖更新策略

- 定期检查 `npm outdated`
- 每月更新一次依赖
- 主要版本升级前查看 changelog
- 使用 `npm ci` 而非 `npm install` 确保一致性
