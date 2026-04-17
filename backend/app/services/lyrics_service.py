from app.models.requests import LyricsGenerateRequest
from app.models.responses import LyricsData
from app.services.minimax_client import MiniMaxClient
from app.utils.exceptions import ServiceError


class LyricsService:
    """歌词生成服务"""

    def __init__(self, client: MiniMaxClient):
        self.client = client

    async def generate(self, request: LyricsGenerateRequest) -> LyricsData:
        try:
            result = await self.client.generate_lyrics(
                mode=request.mode,
                prompt=request.prompt,
                lyrics=request.lyrics,
                title=request.title,
            )

            base_resp = result.get("base_resp", {})
            status_code = base_resp.get("status_code")

            if status_code != 0:
                raise ServiceError(
                    f"MiniMax API error: {base_resp.get('status_msg', 'Unknown error')}",
                    error_code=f"MINIMAX_{status_code}",
                )

            return LyricsData(
                song_title=result.get("song_title", ""),
                style_tags=result.get("style_tags", ""),
                lyrics=result.get("lyrics", ""),
            )
        except ServiceError:
            raise
        except Exception as e:
            raise ServiceError(f"Failed to generate lyrics: {e}") from e
