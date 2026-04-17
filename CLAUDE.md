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
uv pip install -e ".[dev]"
```

## Project Overview

AI 音乐生成工具 (AI Music Generator) - 基于 MiniMax API 的歌词与音乐生成工具。

- **CLI 脚本** (`scripts/`): 命令行工具，直接调用 MiniMax API
- **Web 后端** (`backend/`): FastAPI API 服务，为前端提供接口
- **Web 前端** (`frontend/`): Vue 3 + Naive UI，macOS 风格界面

## 常用命令

### 后端 (backend/)

```bash
cd backend

# 安装依赖
uv venv .venv && .venv\Scripts\activate
uv pip install -e ".[dev]"

# 配置 API Key
cp .env.example .env
# 编辑 .env 填入 MINIMAX_API_KEY

# 启动开发服务器
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# 运行测试
pytest tests/ -v

# API 文档: http://localhost:8000/docs
```

### 前端 (frontend/)

```bash
cd frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev
# 访问 http://localhost:5173

# 运行测试
npm run test
```

### CLI 脚本 (scripts/)

```bash
cd scripts
cp .env.example .env  # 编辑填入 MINIMAX_API_KEY
pip install python-dotenv requests

python generate_lyrics.py   # 生成歌词
python generate_music.py    # 生成音乐
python hex_to_mp3.py        # 转换 hex 音频为 MP3
```

## 代码架构

```
Music/
├── backend/                    # FastAPI 后端
│   ├── app/
│   │   ├── main.py             # 应用入口
│   │   ├── config.py           # 配置管理
│   │   ├── api/v1/             # API 路由 (health, lyrics, music)
│   │   ├── models/             # Pydantic 数据模型
│   │   ├── services/           # 业务逻辑 (MiniMax client, lyrics, music, audio)
│   │   ├── middleware/         # CORS + 错误处理
│   │   └── utils/              # 异常、日志
│   └── tests/                  # pytest 测试
│
├── frontend/                   # Vue 3 前端
│   ├── src/
│   │   ├── api/                # API 客户端
│   │   ├── components/         # Vue 组件 (layout, lyrics, music, settings, common)
│   │   ├── composables/        # 组合式函数
│   │   ├── stores/             # Pinia 状态管理
│   │   ├── views/              # 页面视图
│   │   └── types/              # TypeScript 类型
│   └── tests/
│
├── scripts/                    # 原始 CLI 脚本
│   ├── generate_lyrics.py
│   ├── generate_music.py
│   └── hex_to_mp3.py
│
└── docs/                       # 开发文档
    ├── BACKEND_DEV.md
    ├── FRONTEND_DEV.md
    ├── WEB_APP_REQUIREMENTS.md
    └── api_ref_minimax.md
```

## API 接口

- **Base URL**: `http://localhost:8000/api/v1`
- **健康检查**: `GET /health`
- **歌词生成**: `POST /api/v1/lyrics/generate`
- **音乐生成**: `POST /api/v1/music/generate`
- **音频转换**: `POST /api/v1/music/convert/hex-to-mp3`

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
