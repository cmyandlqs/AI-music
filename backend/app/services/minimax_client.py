import httpx

from app.config import settings
from app.utils.exceptions import MiniMaxAPIError


class MiniMaxClient:
    """MiniMax API 异步客户端"""

    def __init__(self):
        self.client = httpx.AsyncClient(
            base_url=settings.MINIMAX_API_BASE_URL,
            headers={
                "Authorization": f"Bearer {settings.MINIMAX_API_KEY}",
                "Content-Type": "application/json",
            },
            timeout=settings.REQUEST_TIMEOUT,
        )

    async def generate_lyrics(
        self,
        mode: str,
        prompt: str | None = None,
        lyrics: str | None = None,
        title: str | None = None,
    ) -> dict:
        """调用歌词生成 API"""
        payload: dict = {"mode": mode}
        if prompt:
            payload["prompt"] = prompt
        if lyrics:
            payload["lyrics"] = lyrics
        if title:
            payload["title"] = title

        response = await self.client.post("/v1/lyrics_generation", json=payload)

        if response.status_code != 200:
            raise MiniMaxAPIError(
                f"API request failed: {response.status_code}",
                status_code=response.status_code,
                response_data=response.json() if response.content else None,
            )

        return response.json()

    async def generate_music(self, model: str, **kwargs) -> dict:
        """调用音乐生成 API"""
        payload = {"model": model, **kwargs}

        response = await self.client.post("/v1/music_generation", json=payload)

        if response.status_code != 200:
            raise MiniMaxAPIError(
                f"API request failed: {response.status_code}",
                status_code=response.status_code,
                response_data=response.json() if response.content else None,
            )

        return response.json()

    async def close(self):
        await self.client.aclose()


# 全局单例
minimax_client = MiniMaxClient()
