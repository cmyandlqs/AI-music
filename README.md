# AI 音乐生成工具

基于 MiniMax API 的 AI 歌词与音乐生成工具，支持完整的 AI 音乐创作流程。

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## 项目简介

本项目提供了一套完整的 AI 音乐创作解决方案，从歌词创作到音乐生成，全部由 AI 驱动。通过 MiniMax 的强大模型，你可以：

- **生成歌词** - 根据主题描述创作完整歌曲或编辑/续写现有歌词
- **生成音乐** - 根据歌词和风格描述生成高质量音乐
- **音乐翻唱** - 基于参考音频生成不同风格的翻唱版本

## 功能特性

### 歌词生成

- **两种生成模式**
  - `write_full_song` - 创作完整歌曲
  - `edit` - 编辑/续写现有歌词

- **灵活的参数控制**
  - 提示词描述主题和风格
  - 自定义歌曲标题
  - 支持从零创作或基于已有歌词修改

- **结构化输出**
  - 自动生成 14 种结构标签：`[Intro]`, `[Verse]`, `[Pre-Chorus]`, `[Chorus]`, `[Hook]`, `[Drop]`, `[Bridge]`, `[Solo]`, `[Build-up]`, `[Instrumental]`, `[Breakdown]`, `[Break]`, `[Interlude]`, `[Outro]`
  - 生成风格标签，便于音乐生成使用

### 音乐生成

- **四种模型选择**
  | 模型 | 说明 | 权限 |
  |------|------|------|
  | music-2.6 | 文本生成音乐，推荐使用，RPM 较高 | 付费用户 |
  | music-2.6-free | 文本生成音乐，RPM 较低 | 所有用户 |
  | music-cover | 基于参考音频生成翻唱，RPM 较高 | 付费用户 |
  | music-cover-free | 基于参考音频生成翻唱，RPM 较低 | 所有用户 |

- **丰富的生成选项**
  - 自动生成歌词 (`lyrics_optimizer`)
  - 纯音乐模式 (`is_instrumental`)
  - 流式传输 (`stream`)
  - 添加水印 (`aigc_watermark`)

- **音频输出配置**
  - 采样率：16000, 24000, 32000, 44100 Hz
  - 比特率：32000, 64000, 128000, 256000 bps
  - 格式：MP3, WAV, PCM
  - 输出方式：URL (24小时有效) 或 Hex

## 项目结构

```
Music/
├── scripts/                      # 核心脚本目录
│   ├── generate_lyrics.py        # 歌词生成脚本
│   ├── generate_music.py         # 音乐生成脚本
│   ├── hex_to_mp3.py             # Hex音频转MP3工具
│   ├── test_api.py               # API测试脚本
│   │
│   ├── .env                      # 环境变量配置（需自行创建）
│   ├── .env.example              # 环境变量示例
│   │
│   ├── prompt_lyrics.txt         # 歌词生成提示词模板
│   ├── prompt_music.txt          # 音乐生成提示词模板
│   ├── lyrics_music.txt          # 歌词输入文件
│   │
│   ├── generated_lyrics.txt      # 生成的歌词输出
│   ├── music_response.json       # 音乐生成API响应
│   └── output.mp3                # 最终输出的音乐文件
│
├── docs/                         # 文档目录
│   ├── api_ref_minimax.md        # MiniMax API 完整参考
│   └── WEB_APP_REQUIREMENTS.md   # Web应用需求文档
│
└── README.md                     # 本文件
```

## 快速开始

### 1. 环境准备

确保已安装 Python 3.7+

```bash
pip install python-dotenv requests
```

### 2. 配置 API Key

复制 `.env.example` 为 `.env`，填入你的 MiniMax API Key：

```bash
cd scripts
cp .env.example .env
```

编辑 `.env` 文件：

```env
MINIMAX_API_KEY=your_api_key_here

# 歌词生成配置
LYRICS_MODEL=
LYRICS_STYLE_TAGS=

# 音乐生成配置
MUSIC_MODEL=music-2.6
MUSIC_AUTO_GEN_LYRICS=false
MUSIC_INSTRUMENTAL=false
MUSIC_CUSTOM_MODE=false
```

> 获取 API Key：访问 [MiniMax 平台](https://platform.minimaxi.com/user-center/basic-information/interface-key)

### 3. 生成歌词

#### 方式一：完整歌曲创作

编辑 `prompt_lyrics.txt`：

```text
一首关于夏日海边的轻快情歌
风格：Pop, Summer Vibe, Romance
```

运行脚本：

```bash
python generate_lyrics.py
```

#### 方式二：编辑/续写歌词

修改 `generate_lyrics.py` 中的参数：

```python
payload = {
    "mode": "edit",  # 改为 edit 模式
    "prompt": "让副歌更激昂一些",
    "lyrics": "[Chorus]\n原有的副歌内容..."
}
```

生成的歌词会保存到 `generated_lyrics.txt`

### 4. 生成音乐

#### 方式一：使用歌词生成音乐

1. 将生成的歌词复制到 `lyrics_music.txt`
2. 编辑 `prompt_music.txt` 描述音乐风格：

```text
抒情热血，中国风流行
中快节奏，男声独唱
古筝/笛子主奏，鼓组节奏
```

3. 运行脚本：

```bash
python generate_music.py
```

#### 方式二：自动生成歌词

修改 `.env`：

```env
MUSIC_AUTO_GEN_LYRICS=true
```

系统会根据 prompt 自动创作歌词并生成音乐。

#### 方式三：纯音乐生成

修改 `.env`：

```env
MUSIC_INSTRUMENTAL=true
```

生成无人声的纯音乐。

#### 方式四：音乐翻唱

需要修改脚本使用 `music-cover` 模型，并提供参考音频。

### 5. 转换音频

API 返回的音频数据为 hex 格式，运行转换脚本：

```bash
python hex_to_mp3.py
```

最终 MP3 文件会保存为 `output.mp3`

## API 参数详解

### 歌词生成 API 参数

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| mode | string | ✅ | 生成模式：`write_full_song` 或 `edit` |
| prompt | string | ❌ | 提示词，最长 2000 字符，留空时随机生成 |
| lyrics | string | ❌ | 现有歌词，仅 edit 模式，最长 3500 字符 |
| title | string | ❌ | 歌曲标题，保持输出标题一致 |

### 音乐生成 API 参数

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| model | string | ✅ | 模型名称：`music-2.6`, `music-2.6-free`, `music-cover`, `music-cover-free` |
| prompt | string | 条件 | 音乐描述，纯音乐或翻唱模式必填 |
| lyrics | string | 条件 | 歌词内容，非纯音乐模式必填，最长 3500 字符 |
| audio_url | string | 条件 | 参考音频 URL，翻唱模式二选一 |
| audio_base64 | string | 条件 | Base64 音频，翻唱模式二选一 |
| stream | boolean | ❌ | 是否流式传输，默认 false |
| output_format | string | ❌ | 输出格式：`url` 或 `hex`，默认 hex |
| audio_setting | object | ❌ | 音频配置：采样率、比特率、格式 |
| aigc_watermark | boolean | ❌ | 是否添加水印，默认 false |
| lyrics_optimizer | boolean | ❌ | 是否自动生成歌词，默认 false |
| is_instrumental | boolean | ❌ | 是否纯音乐，默认 false |

更多详情请参阅 [docs/api_ref_minimax.md](docs/api_ref_minimax.md)

## 配置说明

### 环境变量 (.env)

| 变量名 | 说明 | 默认值 |
|--------|------|--------|
| MINIMAX_API_KEY | MiniMax API 密钥 | 必填 |
| LYRICS_MODEL | 歌词生成模型 | 空字符串 |
| LYRICS_STYLE_TAGS | 歌词风格标签 | 空字符串 |
| MUSIC_MODEL | 音乐生成模型 | music-2.6 |
| MUSIC_AUTO_GEN_LYRICS | 自动生成歌词 | false |
| MUSIC_INSTRUMENTAL | 纯音乐模式 | false |
| MUSIC_CUSTOM_MODE | 自定义模式 | false |

### 音频输出配置

在 `generate_music.py` 中配置 `audio_setting`：

```python
"audio_setting": {
    "sample_rate": 44100,  # 采样率
    "bitrate": 256000,     # 比特率
    "format": "mp3"        # 格式
}
```

## 示例作品

项目包含一个完整的示例创作：

**《大爱仙尊》** - 古月方源重生励志主题曲

- **主题**：重生后的成长与突破
- **风格**：抒情热血，中国风流行
- **时长**：约 4 分钟
- **特色**：融入《蛊真人》经典名句

查看相关文件：
- `docs/prompt_lyrics.txt` - 歌词创作要求
- `docs/prompt_music.txt` - 音乐制作要求
- `docs/lyrics_music.txt` - 生成的歌词

## 技术栈

### 命令行工具（当前）

| 组件 | 技术 |
|------|------|
| 语言 | Python 3.7+ |
| HTTP | urllib.request / requests |
| 环境配置 | python-dotenv |

### Web 应用（计划中）

详细技术栈请参阅 [Web 应用需求文档](docs/WEB_APP_REQUIREMENTS.md)

| 组件 | 技术选型 |
|------|----------|
| 后端框架 | FastAPI |
| 前端框架 | Vue 3 + TypeScript |
| UI 组件库 | Radix Vue / Naive UI（实现 macOS 风格） |
| 音频播放 | Howler.js + 自定义 UI |
| 状态管理 | Pinia |
| 构建工具 | Vite |
| 样式 | Tailwind CSS |

## 下一步计划

- [ ] macOS 风格 Web 界面（使用 Naive UI 或 Radix Vue）
- [ ] Howler.js 自定义音频播放器
- [ ] 实时音频可视化
- [ ] 生成历史管理
- [ ] 用户账户与云同步
- [ ] 批量生成任务队列
- [ ] 作品分享与社区

## 相关文档

- [MiniMax 官方文档](https://platform.minimaxi.com/docs)
- [Web 应用需求文档](docs/WEB_APP_REQUIREMENTS.md)
- [API 完整参考](docs/api_ref_minimax.md)

## 许可证

MIT License

## 致谢

感谢 MiniMax 提供强大的 AI 音乐生成 API。
