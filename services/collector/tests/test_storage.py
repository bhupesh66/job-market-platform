"""Tests for saving ads to a JSONL file."""

from datetime import UTC, datetime
from pathlib import Path

from collector.models import JobAd
from collector.storage import save_ads

FETCHED_AT = datetime(2026, 12, 22, 9, 0, tzinfo=UTC)


def make_ad(ad_id: str) -> JobAd:
    """Return a small made-up ad."""
    return JobAd(
        id=ad_id,
        headline="Utvecklare i Malmö",
        publication_date=datetime(2026, 12, 20, 8, 0),
        fetched_at=FETCHED_AT,
    )


def test_saving_twice_does_not_duplicate_ads(tmp_path: Path) -> None:
    """A second run replaces the file, and every ad can be read back."""
    path = tmp_path / "data" / "ads.jsonl"
    ads = [make_ad("1"), make_ad("2")]

    save_ads(ads, path)
    save_ads(ads, path)

    lines = path.read_text(encoding="utf-8").splitlines()
    assert [JobAd.model_validate_json(line) for line in lines] == ads
