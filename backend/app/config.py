import json
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # 应用配置
    APP_NAME: str = "AI Music Generator API"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False
    ENVIRONMENT: str = "development"

    # 服务器配置
    HOST: str = "0.0.0.0"
    PORT: int = 8000

    # MiniMax API 配置
    MINIMAX_API_KEY: str = ""
    MINIMAX_API_BASE_URL: str = "https://api.minimaxi.com"

    # 超时配置（秒）
    REQUEST_TIMEOUT: int = 120

    # CORS 配置
    CORS_ORIGINS: list[str] = ["http://localhost:5173", "http://localhost:3000"]
    CORS_ALLOW_CREDENTIALS: bool = True

    # 日志配置
    LOG_LEVEL: str = "INFO"

    model_config = {
        "env_file": ".env",
        "env_file_encoding": "utf-8",
        # CORS_ORIGINS 从 env 读取时是 JSON 字符串，需要解析
        "env_parse_none_str": "",
    }

    @classmethod
    def customize_sources(
        cls,
        settings_cls,
        init_settings,
        env_settings,
        dotenv_settings,
        file_secret_settings,
    ):
        """自定义配置源，支持 JSON 格式的 CORS_ORIGINS"""
        # 先加载环境变量和 .env
        primary = super().customize_sources(
            settings_cls,
            init_settings,
            env_settings,
            dotenv_settings,
            file_secret_settings,
        )

        return primary


settings = Settings()
