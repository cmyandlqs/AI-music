from unittest.mock import AsyncMock, patch

import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_generate_lyrics_success(client: AsyncClient, mock_lyrics_response):
    with patch(
        "app.services.minimax_client.MiniMaxClient.generate_lyrics",
        new_callable=AsyncMock,
        return_value=mock_lyrics_response,
    ):
        response = await client.post(
            "/api/v1/lyrics/generate",
            json={"mode": "write_full_song", "prompt": "A test song"},
        )

    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["data"]["song_title"] == "Test Song"
    assert data["data"]["lyrics"]


@pytest.mark.asyncio
async def test_generate_lyrics_invalid_mode(client: AsyncClient):
    response = await client.post(
        "/api/v1/lyrics/generate",
        json={"mode": "invalid_mode", "prompt": "test"},
    )
    assert response.status_code == 422


@pytest.mark.asyncio
async def test_generate_lyrics_edit_mode_requires_lyrics(client: AsyncClient):
    response = await client.post(
        "/api/v1/lyrics/generate",
        json={"mode": "edit", "prompt": "Edit the lyrics"},
    )
    assert response.status_code == 422


@pytest.mark.asyncio
async def test_generate_lyrics_prompt_too_long(client: AsyncClient):
    response = await client.post(
        "/api/v1/lyrics/generate",
        json={"mode": "write_full_song", "prompt": "A" * 2001},
    )
    assert response.status_code == 422
