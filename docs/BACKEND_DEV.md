# 后端开发文档 - AI 音乐生成 API 服务

## 目录

- [项目概述](#项目概述)
- [技术栈](#技术栈)
- [项目结构](#项目结构)
- [环境配置](#环境配置)
- [API 接口规范](#api-接口规范)
- [数据模型](#数据模型)
- [核心功能实现](#核心功能实现)
- [错误处理](#错误处理)
- [测试计划](#测试计划)
- [部署指南](#部署指南)

---

## 项目概述

本项目是 AI 音乐生成 Web 应用的后端服务，基于 FastAPI 框架构建，提供歌词生成和音乐生成的 RESTful API。

### 职责范围

- 接收前端请求并验证参数
- 调用 MiniMax API
- 处理音频数据转换（Hex ↔ MP3）
- 管理用户配置（LocalStorage 的服务端补充）
- 提供健康检查和状态监控

### 与前端的接口契约

- **通信协议**: HTTP/1.1 或 HTTP/2
- **数据格式**: JSON
- **字符编码**: UTF-8
- **CORS**: 允许前端域名跨域访问

---

## 技术栈

| 组件 | 技术 | 版本 | 用途 |
|------|------|------|------|
| 框架 | FastAPI | ^0.104.0 | Web 框架，自动生成 OpenAPI 文档 |
| 异步运行时 | uvicorn | ^0.24.0 | ASGI 服务器 |
| HTTP 客户端 | httpx | ^0.25.0 | 异步 HTTP 请求 |
| 数据验证 | Pydantic | ^2.5.0 | 请求/响应模型验证 |
| 环境配置 | python-dotenv | ^1.0.0 | 环境变量管理 |
| 音频处理 | none（原生） | - | Hex ↔ Bytes 转换 |
| 测试 | pytest + pytest-asyncio | ^7.4.0 | 单元测试和集成测试 |
| 代码质量 | ruff | ^0.1.0 | 代码格式化和 Linting |

---

## 项目结构

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI 应用入口
│   ├── config.py               # 配置管理
│   │
│   ├── api/                    # API 路由
│   │   ├── __init__.py
│   │   ├── v1/
│   │   │   ├── __init__.py
│   │   │   ├── lyrics.py       # 歌词生成接口
│   │   │   ├── music.py        # 音乐生成接口
│   │   │   └── health.py       # 健康检查
│   │   └── dependencies.py     # 依赖注入
│   │
│   ├── models/                 # Pydantic 数据模型
│   │   ├── __init__.py
│   │   ├── requests.py         # 请求模型
│   │   ├── responses.py        # 响应模型
│   │   └── minimax.py          # MiniMax API 模型
│   │
│   ├── services/               # 业务逻辑
│   │   ├── __init__.py
│   │   ├── minimax_client.py   # MiniMax API 客户端
│   │   ├── lyrics_service.py   # 歌词生成服务
│   │   ├── music_service.py    # 音乐生成服务
│   │   └── audio_converter.py  # 音频转换服务
│   │
│   ├── utils/                  # 工具函数
│   │   ├── __init__.py
│   │   ├── validators.py       # 自定义验证器
│   │   ├── exceptions.py       # 自定义异常
│   │   └── logger.py           # 日志配置
│   │
│   └── middleware/             # 中间件
│       ├── __init__.py
│       ├── cors.py             # CORS 配置
│       └── error_handler.py    # 全局错误处理
│
├── tests/                      # 测试目录
│   ├── __init__.py
│   ├── conftest.py             # pytest 配置
│   ├── test_api/               # API 测试
│   │   ├── test_lyrics.py
│   │   ├── test_music.py
│   │   └── test_health.py
│   ├── test_services/          # 服务测试
│   │   ├── test_minimax_client.py
│   │   ├── test_lyrics_service.py
│   │   └── test_music_service.py
│   └── test_utils/             # 工具测试
│       └── test_audio_converter.py
│
├── .env.example                # 环境变量示例
├── .gitignore
├── pyproject.toml              # 项目配置
├── README.md
└── requirements.txt            # 依赖列表
```

---

## 环境配置

### 环境变量

在项目根目录创建 `.env` 文件：

```env
# 应用配置
APP_NAME=AI Music Generator API
APP_VERSION=1.0.0
DEBUG=false
ENVIRONMENT=development

# 服务器配置
HOST=0.0.0.0
PORT=8000

# MiniMax API 配置
MINIMAX_API_KEY=your_api_key_here
MINIMAX_API_BASE_URL=https://api.minimaxi.com

# 超时配置（秒）
REQUEST_TIMEOUT=120

# CORS 配置
CORS_ORIGINS=["http://localhost:5173", "http://localhost:3000"]
CORS_ALLOW_CREDENTIALS=true

# 日志配置
LOG_LEVEL=INFO
LOG_FORMAT=json

# 文件存储配置
UPLOAD_DIR=./uploads
MAX_UPLOAD_SIZE=52428800  # 50MB in bytes
```

### requirements.txt

```
fastapi==0.104.1
uvicorn[standard]==0.24.0
httpx==0.25.2
pydantic==2.5.0
pydantic-settings==2.1.0
python-dotenv==1.0.0

# 测试
pytest==7.4.3
pytest-asyncio==0.21.1
pytest-cov==4.1.0
httpx==0.25.2  # 用于测试 API 客户端

# 开发工具
ruff==0.1.6
black==23.11.0
mypy==1.7.1
```

---

## API 接口规范

### 基础信息

- **Base URL**: `http://localhost:8000/api/v1`
- **所有响应 JSON 格式**:
  ```json
  {
    "success": true,
    "data": {},
    "message": "string",
    "error": null
  }
  ```

### 通用错误响应

```json
{
  "success": false,
  "data": null,
  "message": "Error description",
  "error": {
    "code": "ERROR_CODE",
    "details": "Additional error details"
  }
}
```

---

### 1. 健康检查

#### GET /health

**描述**: 检查服务健康状态

**请求**: 无

**响应**:
```json
{
  "success": true,
  "data": {
    "status": "healthy",
    "version": "1.0.0",
    "timestamp": "2026-04-16T12:00:00Z"
  },
  "message": "Service is running",
  "error": null
}
```

---

### 2. 歌词生成

#### POST /api/v1/lyrics/generate

**描述**: 生成或编辑歌词

**请求头**:
```
Content-Type: application/json
```

**请求体**:
```json
{
  "mode": "write_full_song",
  "prompt": "一首关于夏日海边的轻快情歌",
  "lyrics": null,
  "title": null
}
```

| 字段 | 类型 | 必填 | 说明 |
|------|------|------|------|
| mode | string | ✅ | `write_full_song` 或 `edit` |
| prompt | string | ❌ | 提示词，最长 2000 字符 |
| lyrics | string | ❌ | 现有歌词（仅 edit 模式），最长 3500 字符 |
| title | string | ❌ | 歌曲标题 |

**成功响应** (200):
```json
{
  "success": true,
  "data": {
    "song_title": "夏日海风的约定",
    "style_tags": "Mandopop, Summer Vibe, Romance, Lightheaded, Beach Pop",
    "lyrics": "[Intro]\\n(Ooh-ooh-ooh)\\n..."
  },
  "message": "Lyrics generated successfully",
  "error": null
}
```

**错误响应** (400):
```json
{
  "success": false,
  "data": null,
  "message": "Validation error",
  "error": {
    "code": "VALIDATION_ERROR",
    "details": {
      "prompt": "Prompt exceeds maximum length of 2000 characters"
    }
  }
}
```

**错误响应** (500):
```json
{
  "success": false,
  "data": null,
  "message": "Failed to generate lyrics",
  "error": {
    "code": "MINIMAX_API_ERROR",
    "details": "API returned error code 1002: Rate limit exceeded"
  }
}
```

---

### 3. 音乐生成

#### POST /api/v1/music/generate

**描述**: 生成音乐或翻唱

**请求头**:
```
Content-Type: application/json
```

**请求体（music-2.6/music-2.6-free）**:
```json
{
  "model": "music-2.6",
  "prompt": "流行音乐, 难过, 适合在下雨的晚上",
  "lyrics": "[Verse]\\n海风轻轻吹拂你发梢...",
  "stream": false,
  "output_format": "hex",
  "audio_setting": {
    "sample_rate": 44100,
    "bitrate": 256000,
    "format": "mp3"
  },
  "aigc_watermark": false,
  "lyrics_optimizer": false,
  "is_instrumental": false
}
```

**请求体（music-cover/music-cover-free）**:
```json
{
  "model": "music-cover",
  "prompt": "爵士风格，女声演唱",
  "audio_url": "https://example.com/audio.mp3",
  "audio_base64": null,
  "lyrics": null,
  "stream": false,
  "output_format": "hex"
}
```

| 字段 | 类型 | 必填 | 说明 |
|------|------|------|------|
| model | string | ✅ | `music-2.6`, `music-2.6-free`, `music-cover`, `music-cover-free` |
| prompt | string | 条件 | 纯音乐或翻唱模式必填 |
| lyrics | string | 条件 | 非纯音乐模式必填，最长 3500 字符 |
| audio_url | string | 条件 | 翻唱模式二选一 |
| audio_base64 | string | 条件 | 翻唱模式二选一 |
| stream | boolean | ❌ | 默认 false |
| output_format | string | ❌ | `url` 或 `hex`，默认 hex |
| audio_setting | object | ❌ | 音频配置 |
| aigc_watermark | boolean | ❌ | 默认 false |
| lyrics_optimizer | boolean | ❌ | 仅 music-2.6 支持 |
| is_instrumental | boolean | ❌ | 仅 music-2.6 支持 |

**成功响应** (200):
```json
{
  "success": true,
  "data": {
    "status": 2,
    "audio": "4944330400000000086a54585858...",
    "extra_info": {
      "music_duration": 25364,
      "music_sample_rate": 44100,
      "music_channel": 2,
      "bitrate": 256000,
      "music_size": 813651
    }
  },
  "message": "Music generated successfully",
  "error": null
}
```

**流式响应** (stream: true):
```
data: {"type": "progress", "progress": 20}

data: {"type": "progress", "progress": 60}

data: {"type": "complete", "data": {"audio": "...", "status": 2}}
```

---

### 4. 音频转换

#### POST /api/v1/audio/convert/hex-to-mp3

**描述**: 将 Hex 格式音频转换为 MP3 文件下载

**请求头**:
```
Content-Type: application/json
```

**请求体**:
```json
{
  "hex_data": "4944330400000000086a54585858...",
  "filename": "output.mp3"
}
```

**响应** (200):
```
Content-Type: audio/mpeg
Content-Disposition: attachment; filename="output.mp3"

<binary audio data>
```

---

## 数据模型

### Pydantic 模型定义

#### 请求模型 (models/requests.py)

```python
from pydantic import BaseModel, Field, field_validator
from typing import Optional, Literal
from enum import Enum


class LyricsMode(str, Enum):
    WRITE_FULL_SONG = "write_full_song"
    EDIT = "edit"


class MusicModel(str, Enum):
    MUSIC_2_6 = "music-2.6"
    MUSIC_2_6_FREE = "music-2.6-free"
    MUSIC_COVER = "music-cover"
    MUSIC_COVER_FREE = "music-cover-free"


class OutputFormat(str, Enum):
    HEX = "hex"
    URL = "url"


class AudioFormat(str, Enum):
    MP3 = "mp3"
    WAV = "wav"
    PCM = "pcm"


class SampleRate(int, Enum):
    RATE_16000 = 16000
    RATE_24000 = 24000
    RATE_32000 = 32000
    RATE_44100 = 44100


class Bitrate(int, Enum):
    RATE_32000 = 32000
    RATE_64000 = 64000
    RATE_128000 = 128000
    RATE_256000 = 256000


class AudioSetting(BaseModel):
    sample_rate: Optional[SampleRate] = SampleRate.RATE_44100
    bitrate: Optional[Bitrate] = Bitrate.RATE_256000
    format: Optional[AudioFormat] = AudioFormat.MP3


class LyricsGenerateRequest(BaseModel):
    mode: LyricsMode
    prompt: Optional[str] = Field(None, max_length=2000)
    lyrics: Optional[str] = Field(None, max_length=3500)
    title: Optional[str] = None

    @field_validator('lyrics')
    def validate_lyrics_for_edit_mode(cls, v, info):
        if info.data.get('mode') == LyricsMode.EDIT and not v:
            raise ValueError('lyrics is required for edit mode')
        return v


class MusicGenerateRequest(BaseModel):
    model: MusicModel
    prompt: Optional[str] = Field(None, max_length=2000)
    lyrics: Optional[str] = Field(None, max_length=3500)
    audio_url: Optional[str] = None
    audio_base64: Optional[str] = None
    stream: bool = False
    output_format: OutputFormat = OutputFormat.HEX
    audio_setting: Optional[AudioSetting] = None
    aigc_watermark: bool = False
    lyrics_optimizer: bool = False
    is_instrumental: bool = False

    @field_validator('audio_url', 'audio_base64')
    def validate_cover_audio(cls, v, info):
        is_cover_model = info.data.get('model') in [
            MusicModel.MUSIC_COVER, MusicModel.MUSIC_COVER_FREE
        ]
        if is_cover_model:
            has_url = info.data.get('audio_url')
            has_base64 = info.data.get('audio_base64')
            if not has_url and not has_base64:
                raise ValueError('audio_url or audio_base64 required for cover models')
            if has_url and has_base64:
                raise ValueError('only one of audio_url or audio_base64 allowed')
        return v
```

#### 响应模型 (models/responses.py)

```python
from pydantic import BaseModel
from typing import Optional, Generic, TypeVar
from datetime import datetime


T = TypeVar('T')


class ApiResponse(BaseModel, Generic[T]):
    success: bool
    data: Optional[T]
    message: str
    error: Optional['ErrorResponse']


class ErrorResponse(BaseModel):
    code: str
    details: Optional[dict] = None


class LyricsGenerateResponse(BaseModel):
    song_title: str
    style_tags: str
    lyrics: str


class MusicGenerateResponse(BaseModel):
    status: int
    audio: Optional[str] = None
    extra_info: Optional['MusicExtraInfo'] = None


class MusicExtraInfo(BaseModel):
    music_duration: int
    music_sample_rate: int
    music_channel: int
    bitrate: int
    music_size: int


class HealthResponse(BaseModel):
    status: str
    version: str
    timestamp: datetime
```

---

## 核心功能实现

### 1. MiniMax API 客户端 (services/minimax_client.py)

```python
import httpx
from typing import Optional, Dict, Any
from app.config import settings
from app.utils.exceptions import MiniMaxAPIError


class MiniMaxClient:
    """MiniMax API 客户端"""

    BASE_URL = "https://api.minimaxi.com"

    def __init__(self, api_key: str):
        self.api_key = api_key
        self.client = httpx.AsyncClient(
            base_url=self.BASE_URL,
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            },
            timeout=settings.REQUEST_TIMEOUT
        )

    async def generate_lyrics(
        self,
        mode: str,
        prompt: Optional[str] = None,
        lyrics: Optional[str] = None,
        title: Optional[str] = None
    ) -> Dict[str, Any]:
        """生成歌词"""
        payload = {"mode": mode}

        if prompt:
            payload["prompt"] = prompt
        if lyrics:
            payload["lyrics"] = lyrics
        if title:
            payload["title"] = title

        response = await self.client.post(
            "/v1/lyrics_generation",
            json=payload
        )

        if response.status_code != 200:
            raise MiniMaxAPIError(
                f"API request failed: {response.status_code}",
                status_code=response.status_code,
                response_data=response.json()
            )

        return response.json()

    async def generate_music(
        self,
        model: str,
        **kwargs
    ) -> Dict[str, Any]:
        """生成音乐"""
        payload = {"model": model, **kwargs}

        response = await self.client.post(
            "/v1/music_generation",
            json=payload
        )

        if response.status_code != 200:
            raise MiniMaxAPIError(
                f"API request failed: {response.status_code}",
                status_code=response.status_code,
                response_data=response.json()
            )

        return response.json()

    async def close(self):
        """关闭客户端"""
        await self.client.aclose()
```

### 2. 歌词生成服务 (services/lyrics_service.py)

```python
from app.models.requests import LyricsGenerateRequest
from app.models.responses import LyricsGenerateResponse
from app.services.minimax_client import MiniMaxClient
from app.utils.exceptions import ServiceError


class LyricsService:
    """歌词生成服务"""

    def __init__(self, client: MiniMaxClient):
        self.client = client

    async def generate(self, request: LyricsGenerateRequest) -> LyricsGenerateResponse:
        """生成歌词"""
        try:
            result = await self.client.generate_lyrics(
                mode=request.mode.value,
                prompt=request.prompt,
                lyrics=request.lyrics,
                title=request.title
            )

            # 检查 MiniMax API 响应
            base_resp = result.get('base_resp', {})
            status_code = base_resp.get('status_code')

            if status_code != 0:
                raise ServiceError(
                    f"MiniMax API error: {base_resp.get('status_msg', 'Unknown error')}",
                    error_code=f"MINIMAX_{status_code}"
                )

            return LyricsGenerateResponse(
                song_title=result.get('song_title', ''),
                style_tags=result.get('style_tags', ''),
                lyrics=result.get('lyrics', '')
            )

        except Exception as e:
            raise ServiceError(f"Failed to generate lyrics: {str(e)}")
```

### 3. 音乐生成服务 (services/music_service.py)

```python
import asyncio
from app.models.requests import MusicGenerateRequest
from app.models.responses import MusicGenerateResponse
from app.services.minimax_client import MiniMaxClient
from app.utils.exceptions import ServiceError


class MusicService:
    """音乐生成服务"""

    def __init__(self, client: MiniMaxClient):
        self.client = client

    async def generate(self, request: MusicGenerateRequest) -> MusicGenerateResponse:
        """生成音乐"""
        try:
            # 构建请求参数
            params = self._build_params(request)

            result = await self.client.generate_music(
                model=request.model.value,
                **params
            )

            # 检查响应
            base_resp = result.get('base_resp', {})
            status_code = base_resp.get('status_code')

            if status_code != 0:
                raise ServiceError(
                    f"MiniMax API error: {base_resp.get('status_msg', 'Unknown error')}",
                    error_code=f"MINIMAX_{status_code}"
                )

            data = result.get('data', {})
            extra_info = result.get('extra_info')

            return MusicGenerateResponse(
                status=data.get('status'),
                audio=data.get('audio'),
                extra_info=extra_info
            )

        except Exception as e:
            raise ServiceError(f"Failed to generate music: {str(e)}")

    def _build_params(self, request: MusicGenerateRequest) -> dict:
        """构建请求参数"""
        params = {}

        # 通用参数
        if request.prompt:
            params['prompt'] = request.prompt
        if request.lyrics:
            params['lyrics'] = request.lyrics
        if request.audio_url:
            params['audio_url'] = request.audio_url
        if request.audio_base64:
            params['audio_base64'] = request.audio_base64

        # 可选参数
        params['stream'] = request.stream
        params['output_format'] = request.output_format.value

        if request.audio_setting:
            params['audio_setting'] = {
                'sample_rate': request.audio_setting.sample_rate,
                'bitrate': request.audio_setting.bitrate,
                'format': request.audio_setting.format.value
            }

        if request.aigc_watermark:
            params['aigc_watermark'] = True

        if request.lyrics_optimizer:
            params['lyrics_optimizer'] = True

        if request.is_instrumental:
            params['is_instrumental'] = True

        return params
```

### 4. 音频转换服务 (services/audio_converter.py)

```python
from typing import BinaryIO


class AudioConverter:
    """音频格式转换服务"""

    @staticmethod
    def hex_to_bytes(hex_string: str) -> bytes:
        """将 Hex 字符串转换为字节数据"""
        try:
            return bytes.fromhex(hex_string)
        except ValueError as e:
            raise ValueError(f"Invalid hex data: {str(e)}")

    @staticmethod
    def bytes_to_hex(data: bytes) -> str:
        """将字节数据转换为 Hex 字符串"""
        return data.hex()

    @staticmethod
    def validate_mp3_header(data: bytes) -> bool:
        """验证 MP3 文件头"""
        # ID3v2 tag
        if data[:3] == b'ID3':
            return True
        # MPEG frame sync
        if data[:2] == b'\xff\xfb' or data[:2] == b'\xff\xfa':
            return True
        return False
```

---

## 错误处理

### 自定义异常 (utils/exceptions.py)

```python
class MiniMaxAPIError(Exception):
    """MiniMax API 错误"""

    def __init__(self, message: str, status_code: int = None, response_data: dict = None):
        self.message = message
        self.status_code = status_code
        self.response_data = response_data
        super().__init__(self.message)


class ServiceError(Exception):
    """服务层错误"""

    def __init__(self, message: str, error_code: str = "SERVICE_ERROR"):
        self.message = message
        self.error_code = error_code
        super().__init__(self.message)


class ValidationError(Exception):
    """验证错误"""

    def __init__(self, message: str, field: str = None):
        self.message = message
        self.field = field
        super().__init__(self.message)
```

### 全局错误处理器 (middleware/error_handler.py)

```python
from fastapi import Request, status
from fastapi.responses import JSONResponse
from app.utils.exceptions import ServiceError, ValidationError
from app.models.responses import ErrorResponse
import logging

logger = logging.getLogger(__name__)


async def service_error_handler(request: Request, exc: ServiceError) -> JSONResponse:
    """处理服务层错误"""
    logger.error(f"Service error: {exc.message}")

    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "success": False,
            "data": None,
            "message": exc.message,
            "error": {
                "code": exc.error_code,
                "details": None
            }
        }
    )


async def validation_error_handler(request: Request, exc: ValidationError) -> JSONResponse:
    """处理验证错误"""
    logger.warning(f"Validation error: {exc.message}")

    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={
            "success": False,
            "data": None,
            "message": "Validation error",
            "error": {
                "code": "VALIDATION_ERROR",
                "details": {
                    exc.field: exc.message if exc.field else exc.message
                }
            }
        }
    )


async def generic_error_handler(request: Request, exc: Exception) -> JSONResponse:
    """处理通用错误"""
    logger.error(f"Unhandled error: {str(exc)}", exc_info=True)

    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "success": False,
            "data": None,
            "message": "Internal server error",
            "error": {
                "code": "INTERNAL_ERROR",
                "details": None
            }
        }
    )
```

### MiniMax 错误码映射

| MiniMax 错误码 | 说明 | HTTP 状态码 | 本地错误码 |
|----------------|------|-------------|-----------|
| 0 | 成功 | 200 | - |
| 1002 | 触发限流 | 429 | MINIMAX_RATE_LIMIT |
| 1004 | 鉴权失败 | 401 | MINIMAX_AUTH_ERROR |
| 1008 | 余额不足 | 402 | MINIMAX_INSUFFICIENT_BALANCE |
| 1026 | 敏感内容 | 400 | MINIMAX_SENSITIVE_CONTENT |
| 2013 | 参数异常 | 400 | MINIMAX_INVALID_PARAMS |
| 2049 | 无效 API Key | 401 | MINIMAX_INVALID_KEY |

---

## 测试计划

### 单元测试

#### 测试文件结构
```
tests/
├── conftest.py                 # pytest 配置和 fixtures
├── test_api/
│   ├── test_lyrics.py          # 歌词生成 API 测试
│   ├── test_music.py           # 音乐生成 API 测试
│   └── test_health.py          # 健康检查测试
├── test_services/
│   ├── test_minimax_client.py  # MiniMax 客户端测试
│   ├── test_lyrics_service.py  # 歌词服务测试
│   └── test_music_service.py   # 音乐服务测试
└── test_utils/
    └── test_audio_converter.py # 音频转换测试
```

#### conftest.py 配置

```python
import pytest
import asyncio
from httpx import AsyncClient, ASGITransport
from app.main import app


@pytest.fixture
def event_loop():
    """创建事件循环"""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest.fixture
async def client():
    """创建测试客户端"""
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as ac:
        yield ac


@pytest.fixture
def mock_minimax_response():
    """Mock MiniMax API 响应"""
    return {
        "song_title": "Test Song",
        "style_tags": "Pop, Test",
        "lyrics": "[Verse]\nTest lyrics\n\n[Chorus]\nTest chorus",
        "base_resp": {
            "status_code": 0,
            "status_msg": "success"
        }
    }
```

#### API 测试示例 (test_api/test_lyrics.py)

```python
import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_generate_lyrics_success(client: AsyncClient, mock_minimax_response):
    """测试成功生成歌词"""
    # Mock the MiniMax client
    from unittest.mock import AsyncMock, patch

    with patch('app.services.minimax_client.MiniMaxClient.generate_lyrics',
               new_callable=AsyncMock, return_value=mock_minimax_response):

        response = await client.post(
            "/api/v1/lyrics/generate",
            json={
                "mode": "write_full_song",
                "prompt": "A test song"
            }
        )

        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert data["data"]["song_title"] == "Test Song"
        assert data["data"]["lyrics"]


@pytest.mark.asyncio
async def test_generate_lyrics_validation_error(client: AsyncClient):
    """测试参数验证错误"""
    response = await client.post(
        "/api/v1/lyrics/generate",
        json={
            "mode": "edit",
            "prompt": "A" * 2001  # 超过最大长度
        }
    )

    assert response.status_code == 422  # Pydantic validation error


@pytest.mark.asyncio
async def test_generate_lyrics_edit_mode_requires_lyrics(client: AsyncClient):
    """测试编辑模式必须提供歌词"""
    response = await client.post(
        "/api/v1/lyrics/generate",
        json={
            "mode": "edit",
            "prompt": "Edit the lyrics"
            # 缺少 lyrics 字段
        }
    )

    assert response.status_code == 400
    data = response.json()
    assert data["success"] is False
    assert "lyrics is required" in data["message"]
```

#### 服务测试示例 (test_services/test_lyrics_service.py)

```python
import pytest
from unittest.mock import AsyncMock, patch
from app.services.lyrics_service import LyricsService
from app.models.requests import LyricsGenerateRequest


@pytest.mark.asyncio
async def test_lyrics_service_generate_success():
    """测试歌词服务成功生成"""
    # Mock MiniMax client
    mock_client = AsyncMock()
    mock_client.generate_lyrics.return_value = {
        "song_title": "Test Song",
        "style_tags": "Pop",
        "lyrics": "[Verse]\nTest",
        "base_resp": {"status_code": 0}
    }

    service = LyricsService(mock_client)
    request = LyricsGenerateRequest(
        mode="write_full_song",
        prompt="Test prompt"
    )

    result = await service.generate(request)

    assert result.song_title == "Test Song"
    assert result.lyrics == "[Verse]\nTest"
    mock_client.generate_lyrics.assert_called_once()


@pytest.mark.asyncio
async def test_lyrics_service_api_error():
    """测试歌词服务处理 API 错误"""
    mock_client = AsyncMock()
    mock_client.generate_lyrics.return_value = {
        "base_resp": {"status_code": 1002, "status_msg": "Rate limit exceeded"}
    }

    service = LyricsService(mock_client)
    request = LyricsGenerateRequest(
        mode="write_full_song",
        prompt="Test prompt"
    )

    with pytest.raises(ServiceError) as exc_info:
        await service.generate(request)

    assert "MINIMAX_1002" in str(exc_info.value)
```

### 集成测试

#### test_integration/test_full_workflow.py

```python
import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_lyrics_to_music_full_workflow(client: AsyncClient):
    """测试从歌词生成到音乐生成的完整流程"""

    # 1. 生成歌词
    lyrics_response = await client.post(
        "/api/v1/lyrics/generate",
        json={
            "mode": "write_full_song",
            "prompt": "A happy summer song"
        }
    )

    assert lyrics_response.status_code == 200
    lyrics_data = lyrics_response.json()
    assert lyrics_data["success"] is True

    generated_lyrics = lyrics_data["data"]["lyrics"]

    # 2. 使用生成的歌词创建音乐
    music_response = await client.post(
        "/api/v1/music/generate",
        json={
            "model": "music-2.6-free",
            "lyrics": generated_lyrics,
            "prompt": "Happy pop music",
            "is_instrumental": False
        }
    )

    # 注意：这个测试需要真实的 API key 或 mock
    # 在 CI/CD 中应该使用 mock
```

### 测试覆盖率目标

| 模块 | 目标覆盖率 | 说明 |
|------|-----------|------|
| API 层 | 80% | 覆盖所有端点和错误场景 |
| 服务层 | 90% | 覆盖业务逻辑和边界情况 |
| 工具层 | 95% | 覆盖所有辅助函数 |
| 总体 | 85% | - |

### 运行测试

```bash
# 运行所有测试
pytest

# 运行特定文件
pytest tests/test_api/test_lyrics.py

# 生成覆盖率报告
pytest --cov=app --cov-report=html

# 查看覆盖率
open htmlcov/index.html
```

---

## 部署指南

### 开发环境

```bash
# 安装依赖
pip install -r requirements.txt

# 配置环境变量
cp .env.example .env
# 编辑 .env 文件

# 启动开发服务器
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# 访问 API 文档
open http://localhost:8000/docs
```

### 生产环境

#### 使用 Docker

```dockerfile
# Dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

```bash
# 构建镜像
docker build -t ai-music-api .

# 运行容器
docker run -d -p 8000:8000 \
  --env-file .env \
  ai-music-api
```

#### 使用 systemd

```ini
# /etc/systemd/system/ai-music-api.service
[Unit]
Description=AI Music Generator API
After=network.target

[Service]
Type=notify
User=www-data
WorkingDirectory=/var/www/ai-music-api
Environment="PATH=/var/www/ai-music-api/venv/bin"
ExecStart=/var/www/ai-music-api/venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8000
Restart=always

[Install]
WantedBy=multi-user.target
```

```bash
# 启用服务
sudo systemctl enable ai-music-api
sudo systemctl start ai-music-api
sudo systemctl status ai-music-api
```

### 性能优化

1. **使用 Gunicorn 多进程**

```bash
gunicorn app.main:app \
  --workers 4 \
  --worker-class uvicorn.workers.UvicornWorker \
  --bind 0.0.0.0:8000
```

2. **启用缓存** (可选)

```python
# 使用 Redis 缓存常见请求
from functools import lru_cache

@lru_cache(maxsize=128)
async def get_cached_lyrics(prompt: str):
    # ...
```

3. **监控和日志**

```python
# 集成 Prometheus
from prometheus_fastapi_instrumentator import Instrumentator

app = FastAPI()
Instrumentator().instrument(app).expose(app)
```

### Zeabur 部署

#### 为什么选择 Zeabur？

Zeabur 是一个现代化的 PaaS 平台，支持一键部署，非常适合个人项目和小型应用。

**优势：**
- 免费额度充足，适合个人使用
- 支持从 GitHub 自动部署
- 内置环境变量管理
- 自动 HTTPS
- 支持数据库和持久化存储

#### 部署前准备

1. **代码推送到 GitHub**
```bash
git add .
git commit -m "chore: prepare for zeabur deployment"
git push origin main
```

2. **准备环境变量**

在 Zeabur 控制台中配置以下环境变量：

```env
MINIMAX_API_KEY=your_api_key_here
APP_NAME=AI Music Generator API
APP_VERSION=1.0.0
DEBUG=false
ENVIRONMENT=production
REQUEST_TIMEOUT=120
LOG_LEVEL=INFO
```

#### 部署步骤

1. **注册并登录 Zeabur**

访问 [zeabur.com](https://zeabur.com) 并使用 GitHub 账号登录

2. **创建新项目**

点击 "New Project" 创建项目

3. **添加后端服务**

选择 "Git" → 选择你的 GitHub 仓库 → 选择 `backend` 目录

4. **配置服务**

```yaml
# Zeabur 会自动检测配置，或手动设置：
Service Type: Python
Build Command: pip install -r requirements.txt
Start Command: uvicorn app.main:app --host 0.0.0.0 --port 8000
```

5. **环境变量配置**

在 Zeabur 控制台的 "Environment Variables" 中添加环境变量

6. **部署**

点击 "Deploy" 开始部署，等待部署完成

7. **获取部署地址**

部署完成后，Zeabur 会提供一个公网访问地址，如：
```
https://your-backend.zeabur.app
```

#### 本地开发 vs 云端部署

| 对比项 | 本地运行 | Zeabur 部署 |
|--------|----------|-------------|
| 成本 | 免费 | 免费额度内 |
| 访问性 | 仅本机 | 公网访问 |
| 用途 | 开发调试 | 分享给朋友使用 |
| 启动方式 | `uvicorn app.main:app --reload` | 自动部署，无需手动启动 |

#### 本地开发运行

开发阶段直接在本地运行即可：

```bash
# 进入后端目录
cd backend

# 安装依赖
pip install -r requirements.txt

# 配置环境变量
cp .env.example .env
# 编辑 .env 文件

# 启动开发服务器
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# 访问 API 文档
open http://localhost:8000/docs
```

---

## 开发规范

### 代码风格

```bash
# 格式化代码
ruff format app/

# 检查代码
ruff check app/

# 类型检查
mypy app/
```

### Git 工作流

```bash
# 创建功能分支
git checkout -b feature/lyrics-generation

# 提交代码
git add .
git commit -m "feat: add lyrics generation endpoint"

# 推送并创建 PR
git push origin feature/lyrics-generation
```

### Commit 规范

遵循 [Conventional Commits](https://www.conventionalcommits.org/):

- `feat:` 新功能
- `fix:` Bug 修复
- `docs:` 文档更新
- `refactor:` 代码重构
- `test:` 测试相关
- `chore:` 构建/工具相关

---

## 附录

### API 状态码参考

| 状态码 | 说明 |
|--------|------|
| 200 | 成功 |
| 400 | 请求参数错误 |
| 401 | 未授权 |
| 429 | 请求过于频繁 |
| 500 | 服务器内部错误 |

### 常见问题

**Q: 如何处理长时间运行的音乐生成任务？**

A: 使用流式响应或实现任务队列（Celery + Redis）。

**Q: 如何保护 API Key？**

A: 使用环境变量，永远不要提交到版本控制。在生产环境使用密钥管理服务（如 AWS Secrets Manager）。

**Q: 如何限制 API 调用频率？**

A: 使用 FastAPI 的 `slowapi` 中间件实现速率限制。
