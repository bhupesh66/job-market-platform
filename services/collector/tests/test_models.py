"""Tests for building a JobAd from one raw JobTech hit."""

from datetime import UTC, datetime

from collector.models import JobAd

FETCHED_AT = datetime(2026, 12, 21, 9, 0, tzinfo=UTC)


def test_from_hit_handles_a_missing_employer() -> None:
    """JobTech sometimes sends null for employer; that must not crash."""
    hit = {
        "id": "1",
        "headline": "Data Engineer",
        "publication_date": "2026-12-20T08:00:00",
        "employer": None,
    }

    ad = JobAd.from_hit(hit, FETCHED_AT)

    assert ad.employer_name is None
