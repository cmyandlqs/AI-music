# AI 音乐生成 Web 应用需求文档

## 项目概述

将现有的命令行 AI 音乐生成工具改造为 macOS 风格的 Web 应用，提供美观、直观的界面来生成歌词和音乐。

## 设计风格

### macOS 风格 UI 设计规范

**视觉特征：**
- **毛玻璃效果 (Frosted Glass)** - 半透明背景，背景模糊
- **圆角设计** - 统一使用 10-16px 圆角
- **柔和阴影** - 轻微的阴影效果，营造层次感
- **SF Pro 字体** - 使用 Apple 系统字体栈
- **卡片式布局** - 内容以卡片形式组织，间距统一
- **流畅动画** - 微妙的过渡和交互动画

**配色方案：**
```css
/* 主色调 - macOS Blue */
--primary: #007AFF;
--primary-hover: #0051D5;

/* 背景色 */
--bg-primary: #F5F5F7;
--bg-card: rgba(255, 255, 255, 0.8);
--bg-sidebar: rgba(245, 245, 247, 0.9);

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
```

**组件样式：**
- **按钮** - 圆角矩形，悬停时轻微放大，点击时缩小
- **输入框** - 浮动标签，聚焦时蓝色边框
- **开关** - iOS 风格的滑动开关
- **下拉菜单** - 毛玻璃背景的下拉面板
- **卡片** - 白色半透明，柔和阴影

---

## 功能模块详解

### 模块一：歌词生成

#### 1.1 基础参数区（卡片式布局）

```
┌─────────────────────────────────────────────────────┐
│ 🎵 歌词生成                           [展开/折叠]    │
├─────────────────────────────────────────────────────┤
│                                                      │
│  生成模式                                            │
│  ○ 写完整歌曲   ● 编辑/续写歌词                      │
│                                                      │
│  提示词 (Prompt)                                     │
│  ┌───────────────────────────────────────────────┐  │
│  │ 描述歌曲主题、风格或编辑方向                   │  │
│  │                                               │  │
│  │ 留空时随机生成                                │  │
│  └───────────────────────────────────────────────┘  │
│  字符数: 0/2000                                     │
│                                                      │
│  歌曲标题 (可选)                                     │
│  ┌───────────────────────────────────────────────┐  │
│  │                                               │  │
│  └───────────────────────────────────────────────┘  │
│                                                      │
│  [编辑模式下可用]                                     │
│  原始歌词                                            │
│  ┌───────────────────────────────────────────────┐  │
│  │ 粘贴或输入要编辑/续写的歌词                    │  │
│  │                                               │  │
│  └───────────────────────────────────────────────┘  │
│  字符数: 0/3500                                     │
│                                                      │
│  [✨ 生成歌词]                                       │
└─────────────────────────────────────────────────────┘
```

#### 1.2 输出展示区

```
┌─────────────────────────────────────────────────────┐
│ 📝 生成结果                                          │
├─────────────────────────────────────────────────────┤
│                                                      │
│  歌曲标题: 夏日海风的约定                             │
│                                                      │
│  风格标签: Mandopop, Summer Vibe, Romance...         │
│                                                      │
│  ┌─────────────────────────────────────────────┐    │
│  │ [Intro]                                     │    │
│  │ (Ooh-ooh-ooh)                               │    │
│  │                                             │    │
│  │ [Verse 1]                                   │    │
│  │ 海风轻轻吹拂你发梢                           │    │
│  │ ...                                         │    │
│  │                                             │    │
│  └─────────────────────────────────────────────┘    │
│                                                      │
│  [📋 复制] [📤 用于音乐生成] [💾 保存]               │
└─────────────────────────────────────────────────────┘
```

---

### 模块二：音乐生成

#### 2.1 模型选择区

```
┌─────────────────────────────────────────────────────┐
│ 🎹 模型选择                                          │
├─────────────────────────────────────────────────────┤
│                                                      │
│  选择模型                                            │
│  ┌─────────────────────────────────────────────┐    │
│  │ music-2.6 (推荐)                    ●        │    │
│  │ ───────────────────────────────────────────  │    │
│  │ 文本生成音乐，仅限付费用户，RPM 较高         │    │
│  │                                              │    │
│  │ music-2.6-free (限免版)            ○         │    │
│  │ ───────────────────────────────────────────  │    │
│  │ 所有用户可用，RPM 较低                       │    │
│  │                                              │    │
│  │ music-cover (翻唱)                   ○        │    │
│  │ ───────────────────────────────────────────  │    │
│  │ 基于参考音频生成翻唱，仅限付费用户           │    │
│  │                                              │    │
│  │ music-cover-free (翻唱限免版)          ○     │    │
│  │ ───────────────────────────────────────────  │    │
│  │ 基于参考音频生成翻唱，所有用户可用           │    │
│  └─────────────────────────────────────────────┘    │
│                                                      │
└─────────────────────────────────────────────────────┘
```

#### 2.2 通用参数区

```
┌─────────────────────────────────────────────────────┐
│ ⚙️ 音乐参数                                          │
├─────────────────────────────────────────────────────┤
│                                                      │
│  音乐描述 (Prompt)                     [音乐-2.6:可选] │
│  ┌───────────────────────────────────────────────┐  │
│  │ 流行音乐, 难过, 适合在下雨的晚上              │  │
│  │                                               │  │
│  │ 描述风格、情绪和场景                          │  │
│  └───────────────────────────────────────────────┘  │
│  字符数: 0/2000                                     │
│                                                      │
│  歌词内容 (Lyrics)                    [音乐-2.6:必填]  │
│  ┌───────────────────────────────────────────────┐  │
│  │ [从歌词生成导入]                              │  │
│  │                                               │  │
│  │ 支持结构标签: [Intro] [Verse] [Chorus]...     │  │
│  └───────────────────────────────────────────────┘  │
│  字符数: 0/3500    [✨ 使用 AI 生成歌词]             │
│                                                      │
└─────────────────────────────────────────────────────┘
```

#### 2.3 高级参数区（可折叠）

```
┌─────────────────────────────────────────────────────┐
│ 🔧 高级设置                            [展开/折叠]   │
├─────────────────────────────────────────────────────┤
│                                                      │
│  生成选项                                            │
│  ┌─────────────────────────────────────────────┐    │
│  │ 流式传输                    [●]             │    │
│  │ 添加水印                    [ ]             │    │
│  │ 自动生成歌词                [ ]             │    │
│  │ 纯音乐（无人声）            [ ]             │    │
│  └─────────────────────────────────────────────┘    │
│                                                      │
│  输出格式                                            │
│  ○ Hex (默认)  ● URL (24小时有效)                   │
│                                                      │
│  音频设置                                            │
│  ┌─────────────────────────────────────────────┐    │
│  │ 采样率: [44100 ▼]     比特率: [256000 ▼]     │    │
│  │ 格式:    [MP3 ▼]                            │    │
│  │                                              │    │
│  │ 可选值:                                      │    │
│  │ • 采样率: 16000, 24000, 32000, 44100        │    │
│  │ • 比特率: 32000, 64000, 128000, 256000      │    │
│  │ • 格式: mp3, wav, pcm                       │    │
│  └─────────────────────────────────────────────┘    │
│                                                      │
└─────────────────────────────────────────────────────┘
```

#### 2.4 翻唱模式专用参数（仅 music-cover 模式显示）

```
┌─────────────────────────────────────────────────────┐
│ 🎤 翻唱设置 (music-cover 专用)                       │
├─────────────────────────────────────────────────────┤
│                                                      │
│  参考音频源                                          │
│  ○ 音频 URL                                         │
│  ● Base64 编码                                       │
│                                                      │
│  音频 URL                                            │
│  ┌───────────────────────────────────────────────┐  │
│  │ https://example.com/audio.mp3                │  │
│  └───────────────────────────────────────────────┘  │
│  要求: 6秒-6分钟, 最大50MB, 支持常见格式           │
│                                                      │
│  或                                                   │
│                                                      │
│  Base64 编码音频                                     │
│  ┌───────────────────────────────────────────────┐  │
│  │ 粘贴 Base64 编码的音频数据                    │  │
│  │                                               │  │
│  └───────────────────────────────────────────────┘  │
│  [📁 上传音频文件并自动编码]                        │
│                                                      │
│  目标风格描述 (必填) [10-300字符]                    │
│  ┌───────────────────────────────────────────────┐  │
│  │ 描述想要的翻唱风格，如"爵士风格，女声"         │  │
│  └───────────────────────────────────────────────┘  │
│                                                      │
└─────────────────────────────────────────────────────┘
```

#### 2.5 生成与输出区

```
┌─────────────────────────────────────────────────────┐
│ 🎵 生成与预览                                        │
├─────────────────────────────────────────────────────┤
│                                                      │
│  [🚀 生成音乐]                                       │
│                                                      │
│  ────────── 生成进度 ──────────                      │
│  ⏳ 正在生成... 预计等待 30 秒                       │
│  ████████████░░░░░░░░░░░░░░░░░░░ 60%                │
│                                                      │
│  ────────── 生成完成 ──────────                      │
│                                                      │
│  📊 音频信息                                          │
│  • 时长: 25.36 秒                                    │
│  • 采样率: 44100 Hz                                  │
│  • 声道: 立体声                                      │
│  • 比特率: 256000 bps                                │
│  • 文件大小: 813 KB                                  │
│                                                      │
│  ▶️ 音频播放器                                       │
│  ┌─────────────────────────────────────────────┐    │
│  │  ▶️  │███████████████████████████│ 0:25     │    │
│  └─────────────────────────────────────────────┘    │
│                                                      │
│  [💾 下载 MP3] [🔁 重新生成] [📋 复制链接]           │
│                                                      │
└─────────────────────────────────────────────────────┘
```

---

### 模块三：设置与配置

```
┌─────────────────────────────────────────────────────┐
│ ⚙️ 设置                              [关闭]         │
├─────────────────────────────────────────────────────┤
│                                                      │
│  API 配置                                            │
│  ┌───────────────────────────────────────────────┐  │
│  │ API Key                                       │  │
│  │ ┌─────────────────────────────────────────┐  │  │
│  │ │ sk-cp-xxxx...                          │  │
│  │ └─────────────────────────────────────────┘  │  │
│  │                                              │  │
│  │ [🔑 获取 API Key]                            │  │
│  └───────────────────────────────────────────────┘  │
│                                                      │
│  默认设置                                            │
│  ┌───────────────────────────────────────────────┐  │
│  │ 默认音乐模型        [music-2.6-free ▼]        │  │
│  │ 默认采样率          [44100 ▼]                 │  │
│  │ 默认比特率          [256000 ▼]                │  │
│  │ 请求超时(秒)        [120]                     │  │
│  └───────────────────────────────────────────────┘  │
│                                                      │
│  [💾 保存设置]                                       │
│                                                      │
└─────────────────────────────────────────────────────┘
```

---

## 页面布局设计

### 方案：侧边栏 + 主内容区

```
┌─────────────────────────────────────────────────────────────┐
│  AI 音乐生成器                         [⚙️设置] [📖帮助]    │
├──────────┬──────────────────────────────────────────────────┤
│          │                                                   │
│ 侧边栏   │  主内容区                                         │
│          │                                                   │
│ 📋 创建   │  ┌─────────────────────────────────────────┐    │
│   • 歌词  │  │                                          │    │
│   • 音乐  │  │  标签页导航                              │    │
│          │  │  [🎵 歌词生成] [🎹 音乐生成] [📚 历史]  │    │
│          │  ├─────────────────────────────────────────┤    │
│          │  │                                          │    │
│ 📚 历史   │  │                                          │    │
│   • 最近  │  │  内容区域（根据标签页切换）              │    │
│   • 收藏  │  │                                          │    │
│          │  │                                          │    │
│ ⚙️ 设置   │  │                                          │    │
│          │  │                                          │    │
│ 📖 帮助   │  │                                          │    │
│          │  │                                          │    │
│          │  └─────────────────────────────────────────┘    │
│          │                                                   │
└──────────┴───────────────────────────────────────────────────┘
```

---

## API 设计

### 歌词生成接口

```typescript
POST /api/lyrics/generate

Request:
{
  mode: "write_full_song" | "edit",
  prompt?: string,        // maxLength: 2000
  lyrics?: string,        // 仅 edit 模式, maxLength: 3500
  title?: string
}

Response:
{
  song_title: string,
  style_tags: string,
  lyrics: string
}
```

### 音乐生成接口

```typescript
POST /api/music/generate

Request:
{
  // 必填
  model: "music-2.6" | "music-2.6-free" | "music-cover" | "music-cover-free",

  // 条件必填
  prompt?: string,        // music-2.6 纯音乐必填, music-cover 必填
  lyrics?: string,        // music-2.6 非纯音乐必填
  audio_url?: string,     // music-cover 二选一
  audio_base64?: string,  // music-cover 二选一

  // 可选
  stream?: boolean,
  output_format?: "url" | "hex",
  audio_setting?: {
    sample_rate?: 16000 | 24000 | 32000 | 44100,
    bitrate?: 32000 | 64000 | 128000 | 256000,
    format?: "mp3" | "wav" | "pcm"
  },
  aigc_watermark?: boolean,
  lyrics_optimizer?: boolean,
  is_instrumental?: boolean
}

Response:
{
  data: {
    status: number,  // 1: 合成中, 2: 已完成
    audio?: string
  },
  extra_info: {
    music_duration: number,
    music_sample_rate: number,
    music_channel: number,
    bitrate: number,
    music_size: number
  }
}
```

---

## 技术栈建议

### 后端

| 组件 | 技术 | 说明 |
|------|------|------|
| 框架 | FastAPI | 现代、高性能，自动生成 API 文档 |
| 环境 | python-dotenv | 环境变量管理 |
| HTTP | httpx | 异步 HTTP 客户端 |
| 验证 | Pydantic | 请求验证 |

### 前端

| 组件 | 技术选型 | 说明 |
|------|----------|------|
| 框架 | Vue 3 + TypeScript | 响应式、类型安全 |
| 构建 | Vite | 快速开发服务器 |
| **UI 组件库** | **Radix Vue / Naive UI** | 推荐，详见下方说明 |
| 状态 | Pinia | 轻量级状态管理 |
| HTTP | Axios | HTTP 客户端 |
| **音频播放** | **Howler.js + 自定义 UI** | 推荐，详见下方说明 |
| 样式 | Tailwind CSS | 快速实现 macOS 风格 |

---

### 前端技术选型详解

#### UI 组件库选择

**为什么推荐使用现成组件库？**

完全手写 Tailwind CSS 来实现细腻的 macOS 风格效果（如 `backdrop-filter: blur` 毛玻璃、柔和阴影、精确的圆角和间距）会非常耗时且难以维护。

**推荐方案：**

| 方案 | 优势 | 适用场景 |
|------|------|----------|
| **Radix Vue** | • 无样式、无障碍的原语组件<br>• 完全自由定制外观<br>• 完美的键盘导航和 ARIA 支持 | 需要高度定制的 macOS 风格 |
| **Naive UI** | • 开箱即用的精美组件<br>• Switch、Input 等组件调整圆角和颜色即可<br>• 内置暗色模式支持 | 快速开发，组件风格接近 macOS |

**Naive UI 实现 macOS 风格示例：**

```vue
<!-- 只需调整圆角、颜色和阴影即可获得 macOS 效果 -->
<n-config-provider :theme="macOSTheme">
  <!-- 圆角卡片 -->
  <n-card :bordered="false" :segmented="{ content: 'soft' }"
          style="
            border-radius: 12px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.08);
            backdrop-filter: blur(20px);
          ">
    <!-- iOS 风格开关 -->
    <n-switch v-model:value="isInstrumental"
              :rail-style="macOSRailStyle"
              style="--n-rail-color: #E5E5EA;" />
  </n-card>
</n-config-provider>
```

**macOS 主题配置（Naive UI）：**

```typescript
const macOSTheme = {
  common: {
    primaryColor: '#007AFF',
    primaryColorHover: '#0051D5',
    primaryColorPressed: '#004BB8',
    borderRadius: '10px',
    boxShadow: '0 2px 8px rgba(0,0,0,0.08)'
  },
  // ... 其他组件主题配置
}
```

#### 音频播放器组件

**为什么不用 HTML5 `<audio>` 标签？**

标准的 `<audio>` 标签无法实现 macOS 风格的自定义 UI，且功能受限（如平滑进度拖拽、精确时间显示、波形可视化）。

**推荐方案：Howler.js + 自定义 UI**

```vue
<template>
  <div class="macos-player">
    <!-- 自定义进度条 -->
    <div class="progress-container" ref="progressRef" @click="seek">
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
      <button @click="togglePlay" class="play-btn">
        <span v-if="isPlaying">⏸</span>
        <span v-else>▶️</span>
      </button>
    </div>
  </div>
</template>

<script setup lang="ts">
import { Howl } from 'howler'
import { ref, onMounted } from 'vue'

const sound = ref<Howl>()
const isPlaying = ref(false)
const progress = ref(0)
const currentTime = ref(0)
const duration = ref(0)

// 播放控制
const togglePlay = () => {
  if (isPlaying.value) {
    sound.value?.pause()
  } else {
    sound.value?.play()
  }
}

// 进度拖拽
const seek = (e: MouseEvent) => {
  const rect = progressRef.value.getBoundingClientRect()
  const percent = (e.clientX - rect.left) / rect.width
  sound.value?.seek(duration.value * percent)
}

onMounted(() => {
  sound.value = new Howl({
    src: [audioUrl],
    html5: true,
    onplay: () => { isPlaying.value = true },
    onpause: () => { isPlaying.value = false },
    onend: () => { isPlaying.value = false }
  })

  // 实时更新进度
  const updateProgress = () => {
    if (isPlaying.value) {
      const seek = sound.value?.seek() as number
      currentTime.value = seek
      duration.value = sound.value?.duration() as number
      progress.value = (seek / duration.value) * 100
      requestAnimationFrame(updateProgress)
    }
  }
  sound.value.on('play', updateProgress)
})
</script>

<style scoped>
/* macOS 风格进度条 */
.progress-container {
  height: 4px;
  background: rgba(0, 0, 0, 0.1);
  border-radius: 2px;
  cursor: pointer;
}

.progress-bar {
  height: 100%;
  background: linear-gradient(90deg, #007AFF, #5AC8FA);
  border-radius: 2px;
  position: relative;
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

/* 播放按钮 */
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
</style>
```

**Howler.js 优势：**

| 特性 | 说明 |
|------|------|
| 跨浏览器兼容 | 统一 API，自动处理浏览器差异 |
| 精确控制 | 支持精确到毫秒的 seek 和淡入淡出 |
| 音频格式 | 自动回退机制，优先 Web Audio API |
| 性能优化 | 音频预加载、内存管理 |
| 流式播放 | 支持边下载边播放 |

**完整技术栈组合：**

```bash
# 核心依赖
npm install vue@3
npm install vite

# UI 组件库（二选一）
npm install radix-vue      # 无障碍原语组件
npm install naive-ui        # 开箱即用的精美组件

# 音频播放
npm install howler           # 音频核心逻辑

# 状态管理和工具
npm install pinia            # 状态管理
npm install axios            # HTTP 客户端

# 样式
npm install -D tailwindcss   # 工具类 CSS
npm install -D autoprefixer  # CSS 前缀
```

---

## 交互流程

### 歌词生成流程

```
用户输入 Prompt
    ↓
选择生成模式
    ↓
[可选] 输入原始歌词（编辑模式）
    ↓
[可选] 输入歌曲标题
    ↓
点击"生成歌词"
    ↓
显示加载动画
    ↓
展示生成结果
    ↓
用户操作：
  - 复制歌词
  - 用于音乐生成
  - 保存到历史
  - 重新生成
```

### 音乐生成流程

```
选择模型
    ↓
[根据模型显示对应参数]
    ↓
输入 Prompt
    ↓
输入歌词（或使用 AI 生成）
    ↓
[翻唱模式] 上传参考音频
    ↓
[可选] 配置高级参数
    ↓
点击"生成音乐"
    ↓
显示进度（流式）/ 等待（非流式）
    ↓
播放音频
    ↓
用户操作：
  - 下载 MP3
  - 重新生成
  - 保存到历史
```

---

## 错误处理

| 错误码 | 说明 | 处理方式 |
|--------|------|----------|
| 0 | 成功 | 显示结果 |
| 1002 | 触发限流 | 提示稍后重试，显示等待时间 |
| 1004 | 鉴权失败 | 提示检查 API Key，跳转设置 |
| 1008 | 余额不足 | 提示充值 |
| 1026 | 敏感内容 | 提示修改输入内容 |
| 2013 | 参数异常 | 高亮错误字段，显示具体问题 |
| 2049 | 无效 API Key | 提示重新配置 |

---

## 数据存储

### LocalStorage 存储

```typescript
// 设置
{
  apiKey: string,
  defaultModel: string,
  defaultSampleRate: number,
  defaultBitrate: number,
  requestTimeout: number
}

// 生成历史
{
  lyrics: [
    { id, title, style_tags, lyrics, createdAt }
  ],
  music: [
    { id, model, prompt, audioUrl, duration, createdAt }
  ]
}
```

---

## 后续扩展

- [ ] 用户账户与云同步
- [ ] 作品分享与社区
- [ ] 批量生成任务队列
- [ ] 实时音频可视化
- [ ] MIDI/乐谱导出
- [ ] 多人协作创作
- [ ] AI 歌词润色工具
- [ ] 音频后期处理（混音、母带）

---

## 部署方案

### 部署架构选择

#### 本地运行 vs 云端部署

根据不同的使用场景，选择合适的部署方式：

| 使用场景 | 推荐方案 | 说明 |
|----------|----------|------|
| **自己使用（开发阶段）** | 本地运行 | 前后端都在本地启动，通过 localhost 访问 |
| **临时给朋友展示** | 内网穿透（ngrok） | 需要你电脑开着，临时使用 |
| **长期给朋友使用** | Zeabur 部署 | 部署一次，随时可用，免费额度足够 |

#### 推荐部署方案：Zeabur

**为什么选择 Zeabur？**

- **免费额度**：提供充足的免费资源，个人使用完全够用
- **一键部署**：连接 GitHub 仓库，自动部署
- **自动 HTTPS**：无需手动配置证书
- **全球加速**：CDN 加速，访问速度快
- **环境变量管理**：安全地管理 API Key 等敏感信息
- **前后端协同**：可以在同一个项目部署前后端

---

### 开发阶段：本地运行

#### 后端本地运行

```bash
# 进入后端目录
cd backend

# 安装依赖
pip install -r requirements.txt

# 配置环境变量
cp .env.example .env
# 编辑 .env 文件，填入 MINIMAX_API_KEY

# 启动开发服务器
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# 访问 API 文档
open http://localhost:8000/docs
```

#### 前端本地运行

```bash
# 进入前端目录
cd frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev

# 访问应用
open http://localhost:5173
```

---

### 生产部署：Zeabur

#### 部署架构

```
┌─────────────────────────────────────────────────────────────┐
│                         Zeabur                              │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│  ┌─────────────────────┐      ┌─────────────────────┐      │
│  │   Frontend Service  │      │   Backend Service   │      │
│  │                     │      │                     │      │
│  │   - Vite Build      │◄────►│   - FastAPI         │      │
│  │   - Static Files    │      │   - Python 3.11     │      │
│  │   - SPA Routing     │      │   - Uvicorn         │      │
│  │                     │      │                     │      │
│  │   https://your-     │      │   https://your-     │      │
│  │   frontend.zeabur   │      │   backend.zeabur    │      │
│  │   .app              │      │   .app              │      │
│  └─────────────────────┘      └─────────────────────┘      │
│           ▲                            ▲                    │
│           │                            │                    │
│           └─────────── 用户 ───────────┘                    │
│                                                               │
└─────────────────────────────────────────────────────────────┘
```

#### 部署步骤

##### 1. 准备工作

确保代码已推送到 GitHub：

```bash
git add .
git commit -m "chore: prepare for zeabur deployment"
git push origin main
```

##### 2. 注册 Zeabur

1. 访问 [zeabur.com](https://zeabur.com)
2. 使用 GitHub 账号登录
3. 创建新项目

##### 3. 部署后端

**添加服务：**
1. 点击 "Add Service"
2. 选择 "Git" → 选择你的 GitHub 仓库
3. 选择 `backend` 目录

**配置服务：**
```yaml
Service Type: Python
Build Command: pip install -r requirements.txt
Start Command: uvicorn app.main:app --host 0.0.0.0 --port 8000
```

**环境变量：**
在 Zeabur 控制台添加：
```env
MINIMAX_API_KEY=your_api_key_here
APP_NAME=AI Music Generator API
DEBUG=false
ENVIRONMENT=production
```

**部署：**
点击 "Deploy"，等待部署完成

**获取地址：**
部署完成后获取后端地址，如：
```
https://your-backend.zeabur.app
```

##### 4. 部署前端

**准备环境变量：**

修改 `frontend/.env.production`：
```bash
VITE_API_BASE_URL=https://your-backend.zeabur.app/api/v1
VITE_APP_NAME=AI Music Generator
VITE_APP_VERSION=1.0.0
```

**添加服务：**
1. 在同一个 Zeabur 项目中
2. 点击 "Add Service"
3. 选择 "Git" → 选择同一个 GitHub 仓库
4. 选择 `frontend` 目录

**配置服务：**
```yaml
Service Type: Static Site (Vite)
Build Command: npm run build
Output Directory: dist
```

**部署：**
点击 "Deploy"，等待部署完成

**获取地址：**
部署完成后获取前端地址，如：
```
https://your-frontend.zeabur.app
```

##### 5. 验证部署

1. 访问前端地址，确认应用加载正常
2. 测试歌词生成功能
3. 测试音乐生成功能
4. 确认音频播放正常

---

### 环境变量配置总览

#### 后端环境变量

| 变量名 | 说明 | 示例 |
|--------|------|------|
| MINIMAX_API_KEY | MiniMax API 密钥 | sk-cp-xxxx... |
| APP_NAME | 应用名称 | AI Music Generator API |
| DEBUG | 调试模式 | false |
| ENVIRONMENT | 运行环境 | production |
| REQUEST_TIMEOUT | 请求超时（秒） | 120 |

#### 前端环境变量

| 变量名 | 说明 | 本地开发示例 | 生产环境示例 |
|--------|------|-------------|-------------|
| VITE_API_BASE_URL | 后端 API 地址 | http://localhost:8000/api/v1 | https://your-backend.zeabur.app/api/v1 |
| VITE_APP_NAME | 应用名称 | AI Music Generator | AI Music Generator |
| VITE_APP_VERSION | 应用版本 | 1.0.0 | 1.0.0 |

---

### 部署后维护

#### 更新部署

当代码推送到 GitHub 后：

1. **自动部署**：Zeabur 会自动检测到更新并重新部署
2. **手动部署**：在 Zeabur 控制台点击 "Redeploy"

#### 监控日志

在 Zeabur 控制台可以查看：
- 部署日志
- 应用日志
- 错误追踪
- 资源使用情况

#### 域名绑定（可选）

如果需要自定义域名：

1. 在 Zeabur 控制台选择服务
2. 点击 "Domains" → "Add Custom Domain"
3. 输入你的域名（如 `music.yourdomain.com`）
4. 按照提示配置 DNS 记录

---

### 成本估算

#### Zeabur 免费额度

| 资源 | 免费额度 |
|------|----------|
| CPU | 足够个人使用 |
| 内存 | 足够个人使用 |
| 流量 | 每月一定额度 |
| 部署次数 | 无限 |

**说明**：免费额度对于个人使用和少量朋友分享完全足够。

#### 何时需要付费？

- 流量超出免费额度
- 需要更多资源
- 需要更多并发用户

对于您当前的使用场景（自用 + 少数朋友），免费额度完全够用。

---

### 备选方案

如果 Zeabur 不适合，可以考虑：

| 方案 | 免费额度 | 优点 | 缺点 |
|------|----------|------|------|
| Railway | $5/月 | 成熟稳定，支持多种语言 | 免费额度每月重置 |
| Render | 有限 | 免费版支持 SSL | 免费版有冷启动 |
| Vercel | 有限 | 前端部署体验极佳 | 主要用于前端 |
| 自建服务器 | 无 | 完全控制 | 需要运维成本 |

---

### 总结

**推荐流程：**

1. **开发阶段**：本地运行前后端
2. **测试阶段**：本地运行，通过内网穿透给朋友试用
3. **生产阶段**：部署到 Zeabur，长期使用

**Zeabur 部署优势：**
- 免费额度充足
- 部署简单，无需运维
- 自动 HTTPS
- 与 GitHub 无缝集成
- 全球加速访问
