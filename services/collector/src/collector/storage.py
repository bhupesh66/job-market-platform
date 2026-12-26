"""Saves job ads to a file."""

from pathlib import Path

from collector.models import JobAd


def save_ads(ads: list[JobAd], path: Path) -> None:
    """Write one ad per line (JSONL), replacing the old file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    temp_path = path.with_name(path.name + ".tmp")
    with temp_path.open("w", encoding="utf-8") as file:
        for ad in ads:
            file.write(ad.model_dump_json() + "\n")
    temp_path.replace(path)  # swap only when the new file is complete
