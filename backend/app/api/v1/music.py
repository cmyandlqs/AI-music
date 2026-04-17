from fastapi import APIRouter
from fastapi.responses import Response

from app.models.requests import HexToMp3Request, MusicGenerateRequest
from app.models.responses import ApiResponse
from app.services.audio_converter import AudioConverter
from app.services.minimax_client import minimax_client
from app.services.music_service import MusicService
from app.utils.exceptions import ServiceError

router = APIRouter()

music_service = MusicService(minimax_client)


@router.post("/generate", response_model=ApiResponse)
async def generate_music(request: MusicGenerateRequest):
    result = await music_service.generate(request)
    return ApiResponse(
        success=True,
        data=result.model_dump(),
        message="Music generated successfully",
        error=None,
    )


@router.post("/convert/hex-to-mp3")
async def hex_to_mp3(request: HexToMp3Request):
    try:
        audio_bytes = AudioConverter.hex_to_bytes(request.hex_data)
    except ValueError as e:
        raise ServiceError(str(e), error_code="INVALID_HEX_DATA") from e

    return Response(
        content=audio_bytes,
        media_type="audio/mpeg",
        headers={
            "Content-Disposition": f'attachment; filename="{request.filename}"',
        },
    )
