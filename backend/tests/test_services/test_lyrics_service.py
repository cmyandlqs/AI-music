from unittest.mock import AsyncMock

import pytest

from app.models.requests import LyricsGenerateRequest
from app.services.lyrics_service import LyricsService
from app.utils.exceptions import ServiceError


@pytest.mark.asyncio
async def test_lyrics_service_generate_success():
    mock_client = AsyncMock()
    mock_client.generate_lyrics.return_value = {
        "song_title": "Test Song",
        "style_tags": "Pop",
        "lyrics": "[Verse]\nTest",
        "base_resp": {"status_code": 0},
    }

    service = LyricsService(mock_client)
    request = LyricsGenerateRequest(mode="write_full_song", prompt="Test prompt")
    result = await service.generate(request)

    assert result.song_title == "Test Song"
    assert result.lyrics == "[Verse]\nTest"
    mock_client.generate_lyrics.assert_called_once()


@pytest.mark.asyncio
async def test_lyrics_service_api_error():
    mock_client = AsyncMock()
    mock_client.generate_lyrics.return_value = {
        "base_resp": {"status_code": 1002, "status_msg": "Rate limit exceeded"},
    }

    service = LyricsService(mock_client)
    request = LyricsGenerateRequest(mode="write_full_song", prompt="Test prompt")

    with pytest.raises(ServiceError) as exc_info:
        await service.generate(request)

    assert "MINIMAX_1002" in str(exc_info.value.error_code)
