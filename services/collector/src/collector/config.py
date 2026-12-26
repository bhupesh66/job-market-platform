import os
from dataclasses import dataclass

DEFAULT_TIMEOUT_SECONDS = 10.0


@dataclass(frozen=True)
class Settings:
    """Collector settings. Build them with Settings.from_env()."""

    jobtech_api_base: str
    timeout_seconds: float = DEFAULT_TIMEOUT_SECONDS

    @classmethod
    def from_env(cls) -> "Settings":
        """Read settings from the environment and fail clearly if one is missing."""

        base = os.environ.get("JOBTECH_API_BASE")

        if not base:
            raise RuntimeError("JOBTECH_API_BASE is not set. Add it to your .env file.")

        return cls(jobtech_api_base=base.strip("/"))
