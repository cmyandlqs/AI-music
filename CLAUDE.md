# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 开发规范

### 环境管理

**必须使用 `uv` 管理虚拟环境，禁止安装到 base 环境。**

```bash
# 创建虚拟环境
uv venv .venv

# 激活（Windows）
.venv\Scripts\activate

# 安装依赖
uv pip install python-dotenv requests

# 或使用 pyproject.toml
uv pip install -e .
```

### 多 Agent 协作（Git Worktree）

本项目采用多 Agent 并行开发模式：

- **前端 Agent** 在 `worktree/frontend/` 分支工作
- **后端 Agent** 在 `worktree/backend/` 分支工作
- **主干** (`main`) 仅用于合并和发布

**重要**：前后端文档（`docs/BACKEND_DEV.md`、`docs/FRONTEND_DEV.md`）必须保持一致。以下内容如有变更，双方必须同步更新：
- API 接口契约（请求/响应格式、字段定义）
- 数据模型（Pydantic models ↔ TypeScript types）
- 环境变量配置
- 技术栈版本

## Project Overview

AI 音乐生成工具 (AI Music Generator) - 基于 MiniMax API 的歌词与音乐生成工具。当前版本是命令行工具，Web 应用（Vue 3 + FastAPI）在 `docs/` 中有详细设计文档但尚未实现。

## 常用命令

### 当前 Python 脚本（scripts/）

```bash
cd scripts

# 配置 API Key
cp .env.example .env
# 编辑 .env 填入 MINIMAX_API_KEY

# 安装依赖
pip install python-dotenv requests

# 生成歌词（编辑 prompt_lyrics.txt）
python generate_lyrics.py

# 生成音乐（编辑 prompt_music.txt 和 lyrics_music.txt）
python generate_music.py

# 转换 hex 音频为 MP3
python hex_to_mp3.py
```

## 代码架构

### 当前结构（scripts/）

```
scripts/
├── generate_lyrics.py      # 歌词生成脚本
├── generate_music.py       # 音乐生成脚本
├── hex_to_mp3.py           # hex→MP3 转换工具
├── prompt_lyrics.txt       # 歌词生成 prompt（修改这里）
├── prompt_music.txt         # 音乐风格 prompt
├── lyrics_music.txt         # 歌词输入文件
├── generated_lyrics.txt     # 生成的歌词输出
├── music_response.json      # 音乐 API 响应
├── output.mp3               # 最终音频输出
├── .env                     # API 密钥配置
└── .env.example             # 环境变量模板
```

### 工作流程

1. 编辑 `prompt_lyrics.txt` → 运行 `generate_lyrics.py` → 输出 `generated_lyrics.txt`
2. 复制歌词到 `lyrics_music.txt`，编辑 `prompt_music.txt` → 运行 `generate_music.py` → 输出 `music_response.json`
3. 运行 `hex_to_mp3.py` 将 hex 数据转为 `output.mp3`

### Web 应用架构

`docs/` 包含完整的前后端开发文档，通过 git worktree 并行开发：

- **前端**: Vue 3 + TypeScript + Naive UI + Tailwind CSS + Howler.js + Pinia + Vite
- **后端**: FastAPI + httpx + Pydantic + uvicorn
- **API Base URL**: `http://localhost:8000/api/v1`

详见 `docs/BACKEND_DEV.md` 和 `docs/FRONTEND_DEV.md`。

## 音乐生成模型

| 模型 | 用途 | 权限 |
|------|------|------|
| `music-2.6` | 文本生成音乐 | 付费用户 |
| `music-2.6-free` | 文本生成音乐 | 所有用户 |
| `music-cover` | 音频翻唱 | 付费用户 |
| `music-cover-free` | 音频翻唱 | 所有用户 |

## MiniMax API 端点

- 歌词生成: `POST https://api.minimaxi.com/v1/lyrics_generation`
- 音乐生成: `POST https://api.minimaxi.com/v1/music_generation`
