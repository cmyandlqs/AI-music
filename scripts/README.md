# MiniMax Music Scripts

调用 MiniMax API 生成歌词和音乐的脚本。

## 文件说明

```
scripts/
├── generate_lyrics.py    # 歌词生成脚本
├── generate_music.py     # 音乐生成脚本
├── prompt_lyrics.txt      # 歌词生成 prompt 文件（修改这里）
├── prompt_music.txt       # 音乐生成 prompt 文件（修改这里）
├── lyrics_music.txt       # 歌词文件（生成音乐时用）
├── .env                   # API 密钥配置
├── .env.example           # 环境变量模板
└── README.md              # 本文件
```

## 快速开始

### 1. 复制并配置 .env

```bash
cd scripts
cp .env.example .env
```

编辑 `.env`，填入你的 API Key：

```env
MINIMAX_API_KEY=your_api_key_here
```

### 2. 安装依赖

```bash
pip install python-dotenv
```

### 3. 修改 Prompt 文件

**生成歌词**：编辑 `prompt_lyrics.txt`

**生成音乐**：编辑 `prompt_music.txt` 和 `lyrics_music.txt`

### 4. 运行脚本

```bash
# 生成歌词
python generate_lyrics.py

# 生成音乐
python generate_music.py
```

### 5. 输出

- `generated_lyrics.txt` - 生成的歌词
- `music_response.json` - 音乐生成 API 响应

---

## 歌词生成配置 (.env)

| 变量 | 必填 | 描述 |
|------|------|------|
| `MINIMAX_API_KEY` | 是 | MiniMax API 密钥 |
| `LYRICS_STYLE_TAGS` | 否 | 风格标签，如 `Pop, Rock` |
| `LYRICS_MODEL` | 否 | 模型名称 |

## 音乐生成配置 (.env)

| 变量 | 必填 | 描述 |
|------|------|------|
| `MUSIC_MODEL` | 否 | 模型名称，默认 `music-2.6` |
| `MUSIC_AUTO_GEN_LYRICS` | 否 | 自动从 prompt 生成歌词 (`true`/`false`) |
| `MUSIC_INSTRUMENTAL` | 否 | 生成纯音乐 (`true`/`false`) |
| `MUSIC_CUSTOM_MODE` | 否 | 自定义模式 (`true`/`false`) |

---

## Prompt 文件说明

### prompt_lyrics.txt

歌词生成的完整 prompt，包括：
- 主题、风格、结构要求
- 需要融入的元素/语录
- 情绪走向、格式要求

### prompt_music.txt

音乐生成的 prompt，描述：
- 音乐风格（如 `E minor, 90 BPM, acoustic guitar ballad`）
- 情绪、乐器、人声等

### lyrics_music.txt

歌词文件，当 `MUSIC_AUTO_GEN_LYRICS=false` 时使用。

格式示例：
```
[verse]
Streetlights flicker, the night breeze sighs
Shadows stretch as I walk alone
[chorus]
Pushing the wooden door, the aroma spreads
```

---

## 音乐 Prompt 格式参考

```
[调性], [BPM], [流派], [情绪], [人声描述], [主要乐器], [制作风格]
```

示例：
- `E minor, 90 BPM, acoustic guitar ballad, male vocal, emotional`
- `C major, 120 BPM, Chinese pop style, passionate, male vocal, traditional instruments`

---

## 模型说明

| 模型 | 描述 |
|------|------|
| `music-2.0` | 最新音乐生成模型 |
| `music-2.6` | 支持自动歌词生成和纯音乐（推荐） |
| `music-2.6-free` | 免费版本 |
