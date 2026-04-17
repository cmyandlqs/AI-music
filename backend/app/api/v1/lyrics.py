from fastapi import APIRouter

from app.models.requests import LyricsGenerateRequest
from app.models.responses import ApiResponse
from app.services.lyrics_service import LyricsService
from app.services.minimax_client import minimax_client

router = APIRouter()

lyrics_service = LyricsService(minimax_client)


@router.post("/generate", response_model=ApiResponse)
async def generate_lyrics(request: LyricsGenerateRequest):
    result = await lyrics_service.generate(request)
    return ApiResponse(
        success=True,
        data=result.model_dump(),
        message="Lyrics generated successfully",
        error=None,
    )
