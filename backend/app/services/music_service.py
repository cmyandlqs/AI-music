from app.models.requests import MusicGenerateRequest
from app.models.responses import MusicData, MusicExtraInfo
from app.services.minimax_client import MiniMaxClient
from app.utils.exceptions import ServiceError


class MusicService:
    """音乐生成服务"""

    def __init__(self, client: MiniMaxClient):
        self.client = client

    async def generate(self, request: MusicGenerateRequest) -> MusicData:
        try:
            params = self._build_params(request)
            result = await self.client.generate_music(model=request.model, **params)

            base_resp = result.get("base_resp", {})
            status_code = base_resp.get("status_code")

            if status_code != 0:
                raise ServiceError(
                    f"MiniMax API error: {base_resp.get('status_msg', 'Unknown error')}",
                    error_code=f"MINIMAX_{status_code}",
                )

            data = result.get("data", {})
            extra_info_raw = result.get("extra_info")
            extra_info = MusicExtraInfo(**extra_info_raw) if extra_info_raw else None

            return MusicData(
                status=data.get("status"),
                audio=data.get("audio"),
                extra_info=extra_info,
            )
        except ServiceError:
            raise
        except Exception as e:
            raise ServiceError(f"Failed to generate music: {e}") from e

    def _build_params(self, request: MusicGenerateRequest) -> dict:
        params: dict = {}

        if request.prompt:
            params["prompt"] = request.prompt
        if request.lyrics:
            params["lyrics"] = request.lyrics
        if request.audio_url:
            params["audio_url"] = request.audio_url
        if request.audio_base64:
            params["audio_base64"] = request.audio_base64

        params["stream"] = request.stream
        params["output_format"] = request.output_format

        if request.audio_setting:
            params["audio_setting"] = {
                "sample_rate": request.audio_setting.sample_rate,
                "bitrate": request.audio_setting.bitrate,
                "format": request.audio_setting.format.value,
            }

        if request.aigc_watermark:
            params["aigc_watermark"] = True
        if request.lyrics_optimizer:
            params["lyrics_optimizer"] = True
        if request.is_instrumental:
            params["is_instrumental"] = True

        return params
