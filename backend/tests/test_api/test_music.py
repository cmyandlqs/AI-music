from unittest.mock import AsyncMock, patch

import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_generate_music_success(client: AsyncClient, mock_music_response):
    with patch(
        "app.services.minimax_client.MiniMaxClient.generate_music",
        new_callable=AsyncMock,
        return_value=mock_music_response,
    ):
        response = await client.post(
            "/api/v1/music/generate",
            json={
                "model": "music-2.6",
                "prompt": "Happy pop",
                "lyrics": "[Verse]\nHello world",
            },
        )

    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["data"]["status"] == 2
    assert data["data"]["audio"]


@pytest.mark.asyncio
async def test_generate_music_invalid_model(client: AsyncClient):
    response = await client.post(
        "/api/v1/music/generate",
        json={"model": "invalid-model", "prompt": "test"},
    )
    assert response.status_code == 422


@pytest.mark.asyncio
async def test_generate_music_cover_requires_audio(client: AsyncClient):
    response = await client.post(
        "/api/v1/music/generate",
        json={"model": "music-cover", "prompt": "Jazz cover"},
    )
    assert response.status_code == 422


@pytest.mark.asyncio
async def test_hex_to_mp3(client: AsyncClient):
    # "ID3" header in hex = 494433
    hex_data = "4944330400000000"
    response = await client.post(
        "/api/v1/music/convert/hex-to-mp3",
        json={"hex_data": hex_data, "filename": "test.mp3"},
    )
    assert response.status_code == 200
    assert response.headers["content-type"] == "audio/mpeg"
    assert "attachment" in response.headers["content-disposition"]


@pytest.mark.asyncio
async def test_hex_to_mp3_invalid_hex(client: AsyncClient):
    response = await client.post(
        "/api/v1/music/convert/hex-to-mp3",
        json={"hex_data": "ZZZ", "filename": "test.mp3"},
    )
    assert response.status_code == 500
    data = response.json()
    assert data["success"] is False
