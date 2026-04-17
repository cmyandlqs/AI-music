# AI 音乐生成器

基于 MiniMax API 的 AI 歌词与音乐生成工具。支持 CLI 脚本和 Web 界面两种使用方式。

## 快速开始

### 获取 API Key

访问 [MiniMax 平台](https://platform.minimaxi.com/user-center/basic-information/interface-key) 获取 API Key。

---

### 方式一：Web 应用（推荐）

**后端：**

```bash
cd backend
cp .env.example .env          # 编辑 .env 填入 MINIMAX_API_KEY
uv venv .venv                 # 创建虚拟环境
.venv\Scripts\activate        # Windows 激活
uv pip install -e ".[dev]"    # 安装依赖
uvicorn app.main:app --reload # 启动后端 http://localhost:8000
```

**前端：**

```bash
cd frontend
npm install                   # 安装依赖
npm run dev                   # 启动前端 http://localhost:5173
```

打开 `http://localhost:5173` 即可使用。

---

### 方式二：CLI 脚本

```bash
cd scripts
cp .env.example .env          # 编辑 .env 填入 MINIMAX_API_KEY
pip install python-dotenv requests

# 1. 编辑 prompt_lyrics.txt 描述主题 → 生成歌词
python generate_lyrics.py

# 2. 复制歌词到 lyrics_music.txt，编辑 prompt_music.txt → 生成音乐
python generate_music.py

# 3. 转换 hex 音频为 MP3
python hex_to_mp3.py
```

---

## 项目结构

```
Music/
├── backend/          # FastAPI 后端（Python 3.11+）
│   ├── app/          #   API 路由、数据模型、业务逻辑
│   └── tests/        #   pytest 测试（18 个）
├── frontend/         # Vue 3 前端（TypeScript）
│   └── src/          #   组件、状态管理、API 客户端
├── scripts/          # CLI 脚本（Python 3.7+）
└── docs/             # 设计文档 & API 参考
```

## API 端点

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/health` | 健康检查 |
| POST | `/api/v1/lyrics/generate` | 生成歌词 |
| POST | `/api/v1/music/generate` | 生成音乐 |
| POST | `/api/v1/music/convert/hex-to-mp3` | Hex 转 MP3 |

API 文档：`http://localhost:8000/docs`

## 音乐模型

| 模型 | 说明 | 权限 |
|------|------|------|
| `music-2.6` | 文本生成音乐（推荐） | 付费用户 |
| `music-2.6-free` | 文本生成音乐（限免） | 所有用户 |
| `music-cover` | 音频翻唱 | 付费用户 |
| `music-cover-free` | 音频翻唱（限免） | 所有用户 |

## 技术栈

| 层 | 技术 |
|----|------|
| 后端 | FastAPI + httpx + Pydantic v2 + uvicorn |
| 前端 | Vue 3 + TypeScript + Naive UI + Tailwind CSS + Howler.js + Pinia |
| 构建 | Vite |
| API | MiniMax Music API |

## 许可证

MIT License
