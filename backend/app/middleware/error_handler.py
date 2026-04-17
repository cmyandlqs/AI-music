import logging

from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse

from app.utils.exceptions import MiniMaxAPIError, ServiceError, ValidationError

logger = logging.getLogger(__name__)


def setup_error_handlers(app: FastAPI):
    @app.exception_handler(ServiceError)
    async def handle_service_error(request: Request, exc: ServiceError):
        logger.error("Service error: %s", exc.message)
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={
                "success": False,
                "data": None,
                "message": exc.message,
                "error": {"code": exc.error_code, "details": None},
            },
        )

    @app.exception_handler(ValidationError)
    async def handle_validation_error(request: Request, exc: ValidationError):
        logger.warning("Validation error: %s", exc.message)
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={
                "success": False,
                "data": None,
                "message": "Validation error",
                "error": {
                    "code": "VALIDATION_ERROR",
                    "details": {exc.field: exc.message} if exc.field else exc.message,
                },
            },
        )

    @app.exception_handler(MiniMaxAPIError)
    async def handle_minimax_error(request: Request, exc: MiniMaxAPIError):
        logger.error("MiniMax API error: %s", exc.message)

        # MiniMax 错误码到 HTTP 状态码的映射
        minimax_status_code = None
        if exc.response_data:
            minimax_status_code = exc.response_data.get("base_resp", {}).get(
                "status_code"
            )

        http_status = _map_minimax_status(minimax_status_code, exc.status_code)

        return JSONResponse(
            status_code=http_status,
            content={
                "success": False,
                "data": None,
                "message": exc.message,
                "error": {
                    "code": (
                        f"MINIMAX_{minimax_status_code}"
                        if minimax_status_code
                        else "MINIMAX_API_ERROR"
                    ),
                    "details": exc.response_data,
                },
            },
        )

    @app.exception_handler(Exception)
    async def handle_generic_error(request: Request, exc: Exception):
        logger.exception("Unhandled error: %s", str(exc))
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={
                "success": False,
                "data": None,
                "message": "Internal server error",
                "error": {"code": "INTERNAL_ERROR", "details": None},
            },
        )


def _map_minimax_status(minimax_code: int | None, http_fallback: int | None) -> int:
    """将 MiniMax 错误码映射为 HTTP 状态码"""
    mapping = {
        1002: status.HTTP_429_TOO_MANY_REQUESTS,
        1004: status.HTTP_401_UNAUTHORIZED,
        1008: status.HTTP_402_PAYMENT_REQUIRED,
        1026: status.HTTP_400_BAD_REQUEST,
        2013: status.HTTP_400_BAD_REQUEST,
        2049: status.HTTP_401_UNAUTHORIZED,
    }
    if minimax_code and minimax_code in mapping:
        return mapping[minimax_code]
    return http_fallback or status.HTTP_500_INTERNAL_SERVER_ERROR
