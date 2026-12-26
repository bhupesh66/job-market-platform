"""Tests for reading the settings."""

from pathlib import Path

import pytest
from pydantic import ValidationError

from collector.config import Settings


@pytest.fixture(autouse=True)
def clean_environment(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """Run in an empty folder, so the real .env and variables are not used."""
    monkeypatch.chdir(tmp_path)
    for name in ("JOBTECH_API_BASE", "JOBTECH_TIMEOUT_SECONDS", "ADS_OUTPUT_PATH"):
        monkeypatch.delenv(name, raising=False)


def test_settings_are_read_from_the_env_file(tmp_path: Path) -> None:
    """Values come from .env, text becomes a number, other lines are ignored."""
    (tmp_path / ".env").write_text(
        "JOBTECH_API_BASE=https://example.com\n"
        "JOBTECH_TIMEOUT_SECONDS=5\n"
        "MODEL_NAME=not-for-the-collector\n",
        encoding="utf-8",
    )

    settings = Settings()  # type: ignore[call-arg]

    assert str(settings.jobtech_api_base) == "https://example.com/"
    assert settings.jobtech_timeout_seconds == 5.0


def test_missing_address_is_an_error() -> None:
    """The collector must not start without the JobTech address."""
    with pytest.raises(ValidationError, match="jobtech_api_base"):
        Settings()  # type: ignore[call-arg]
