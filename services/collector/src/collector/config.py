"""Collector settings, read from environment variables or the .env file."""

from pathlib import Path

from pydantic import HttpUrl, PositiveFloat, PositiveInt
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Each field is filled from the variable with the same name in capitals."""

    # .env is shared by the whole project, so ignore the lines we do not use
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    jobtech_api_base: HttpUrl
    jobtech_timeout_seconds: PositiveFloat = 10.0
    jobtech_max_attempts: PositiveInt = 4
    jobtech_requests_per_second: PositiveFloat = 5.0
    ads_output_path: Path = Path("data/ads.jsonl")
