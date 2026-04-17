from datetime import datetime, timezone

from fastapi import APIRouter

from app.config import settings
from app.models.responses import ApiResponse, HealthData

router = APIRouter(tags=["Health"])


@router.get("/health", response_model=ApiResponse)
async def health_check():
    return ApiResponse(
        success=True,
        data=HealthData(
            status="healthy",
            version=settings.APP_VERSION,
            timestamp=datetime.now(timezone.utc),
        ).model_dump(),
        message="Service is running",
        error=None,
    )
