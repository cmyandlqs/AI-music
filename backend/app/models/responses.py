from datetime import datetime

from pydantic import BaseModel


class ErrorResponse(BaseModel):
    code: str
    details: str | dict | None = None


class ApiResponse(BaseModel):
    success: bool
    data: dict | list | None = None
    message: str
    error: ErrorResponse | None = None


class LyricsData(BaseModel):
    song_title: str
    style_tags: str
    lyrics: str


class MusicExtraInfo(BaseModel):
    music_duration: int
    music_sample_rate: int
    music_channel: int
    bitrate: int
    music_size: int


class MusicData(BaseModel):
    status: int
    audio: str | None = None
    extra_info: MusicExtraInfo | None = None


class HealthData(BaseModel):
    status: str
    version: str
    timestamp: datetime
