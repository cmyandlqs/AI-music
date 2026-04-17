import pytest
from httpx import ASGITransport, AsyncClient

from app.main import app


@pytest.fixture
async def client():
    async with AsyncClient(
        transport=ASGITransport(app=app), base_url="http://test"
    ) as ac:
        yield ac


@pytest.fixture
def mock_lyrics_response():
    return {
        "song_title": "Test Song",
        "style_tags": "Pop, Test",
        "lyrics": "[Verse]\nTest lyrics\n\n[Chorus]\nTest chorus",
        "base_resp": {"status_code": 0, "status_msg": "success"},
    }


@pytest.fixture
def mock_music_response():
    return {
        "data": {
            "audio": "4944330400000000",
            "status": 2,
        },
        "extra_info": {
            "music_duration": 25364,
            "music_sample_rate": 44100,
            "music_channel": 2,
            "bitrate": 256000,
            "music_size": 813651,
        },
        "base_resp": {"status_code": 0, "status_msg": "success"},
    }
