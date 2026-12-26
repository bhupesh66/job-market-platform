"""Tests for fetching pages and turning raw hits into JobAd objects."""

import asyncio
from datetime import UTC, datetime
from typing import Any

from collector.__main__ import PAGE_SIZE, fetch_all_hits, parse_ads
from collector.client import JobTechClient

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
    hits = [
        make_hit("1", "2026-12-20T08:00:00"),
        make_hit("2", None),
        make_hit("3", "2026-12-21T08:00:00"),
    ]

    ads = parse_ads(hits, FETCHED_AT)

    assert [ad.id for ad in ads] == ["1", "3"]


class FakeClient(JobTechClient):
    """Pretend JobTech website with a fixed number of ads. No network."""

    def __init__(self, total: int) -> None:
        self.total = total
        self.offsets: list[int] = []

    async def fetch_page(
        self, query: str, limit: int, offset: int = 0
    ) -> dict[str, Any]:
        """Return the made-up ads between offset and offset + limit."""
        self.offsets.append(offset)
        last = min(offset + limit, self.total)
        return {"hits": [{"id": str(number)} for number in range(offset, last)]}


def test_fetch_all_hits_stops_at_the_last_page() -> None:
    """With two and a half pages of ads, exactly three pages are fetched."""
    total = PAGE_SIZE * 2 + PAGE_SIZE // 2
    client = FakeClient(total)

    hits = asyncio.run(fetch_all_hits(client, "any"))

    assert client.offsets == [0, PAGE_SIZE, PAGE_SIZE * 2]
    assert [hit["id"] for hit in hits] == [str(number) for number in range(total)]
