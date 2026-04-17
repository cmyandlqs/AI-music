from enum import Enum, IntEnum

from pydantic import BaseModel, Field, field_validator, model_validator


class OutputFormat(str, Enum):
    HEX = "hex"
    URL = "url"


class AudioFormat(str, Enum):
    MP3 = "mp3"
    WAV = "wav"
    PCM = "pcm"


class SampleRate(IntEnum):
    RATE_16000 = 16000
    RATE_24000 = 24000
    RATE_32000 = 32000
    RATE_44100 = 44100


class Bitrate(IntEnum):
    RATE_32000 = 32000
    RATE_64000 = 64000
    RATE_128000 = 128000
    RATE_256000 = 256000


class AudioSetting(BaseModel):
    sample_rate: SampleRate = SampleRate.RATE_44100
    bitrate: Bitrate = Bitrate.RATE_256000
    format: AudioFormat = AudioFormat.MP3


class LyricsGenerateRequest(BaseModel):
    mode: str
    prompt: str | None = Field(None, max_length=2000)
    lyrics: str | None = Field(None, max_length=3500)
    title: str | None = None

    @field_validator("mode")
    @classmethod
    def validate_mode(cls, v):
        if v not in ("write_full_song", "edit"):
            raise ValueError("mode must be 'write_full_song' or 'edit'")
        return v

    @model_validator(mode="after")
    def validate_edit_mode(self):
        if self.mode == "edit" and not self.lyrics:
            raise ValueError("lyrics is required for edit mode")
        return self


class MusicGenerateRequest(BaseModel):
    model: str
    prompt: str | None = Field(None, max_length=2000)
    lyrics: str | None = Field(None, max_length=3500)
    audio_url: str | None = None
    audio_base64: str | None = None
    stream: bool = False
    output_format: OutputFormat = OutputFormat.HEX
    audio_setting: AudioSetting | None = None
    aigc_watermark: bool = False
    lyrics_optimizer: bool = False
    is_instrumental: bool = False

    @field_validator("model")
    @classmethod
    def validate_model(cls, v):
        valid = ("music-2.6", "music-2.6-free", "music-cover", "music-cover-free")
        if v not in valid:
            raise ValueError(f"model must be one of {valid}")
        return v

    @model_validator(mode="after")
    def validate_cover_audio(self):
        is_cover = self.model in ("music-cover", "music-cover-free")
        if is_cover:
            if not self.audio_url and not self.audio_base64:
                raise ValueError("audio_url or audio_base64 required for cover models")
            if self.audio_url and self.audio_base64:
                raise ValueError("only one of audio_url or audio_base64 allowed")
        return self


class HexToMp3Request(BaseModel):
    hex_data: str
    filename: str = "output.mp3"
