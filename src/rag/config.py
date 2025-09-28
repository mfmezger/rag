"""Loading the Settings via Pydantic."""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Config(BaseSettings):
    """Loading the settings with pydantic."""

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    gemini_api_key: str


config = Config()  # pyright: ignore[reportCallIssue]
