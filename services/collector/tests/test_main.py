"""Tests for turning raw JobTech hits into JobAd objects."""

from datetime import UTC, datetime
from typing import Any

from collector.__main__ import parse_ads

FETCHED_AT = datetime(2026, 12, 21, 9, 0, tzinfo=UTC)


def make_hit(ad_id: str, publication_date: str | None) -> dict[str, Any]:
    """Return a small made-up hit, shaped like the JobTech response."""
    return {
        "id": ad_id,
        "headline": "Data Engineer",
        "publication_date": publication_date,
    }


def test_parse_ads_skips_the_bad_ad_and_keeps_the_rest() -> None:
    """An ad without a publication date must not stop the ads after it."""
    raw = {
        "hits": [
            make_hit("1", "2026-12-20T08:00:00"),
            make_hit("2", None),
            make_hit("3", "2026-12-21T08:00:00"),
        ]
    }

    ads = parse_ads(raw, FETCHED_AT)

    assert [ad.id for ad in ads] == ["1", "3"]
