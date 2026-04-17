from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.v1 import lyrics, music
from app.api.v1.health import router as health_router
from app.config import settings
from app.middleware.cors import setup_cors
from app.middleware.error_handler import setup_error_handlers
from app.services.minimax_client import minimax_client
from app.utils.logger import setup_logger

logger = setup_logger("app", settings.LOG_LEVEL)


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info(f"Starting {settings.APP_NAME} v{settings.APP_VERSION}")
    yield
    logger.info("Shutting down...")
    await minimax_client.close()


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    lifespan=lifespan,
)

setup_cors(app)
setup_error_handlers(app)

app.include_router(health_router)
app.include_router(lyrics.router, prefix="/api/v1/lyrics", tags=["Lyrics"])
app.include_router(music.router, prefix="/api/v1/music", tags=["Music"])
