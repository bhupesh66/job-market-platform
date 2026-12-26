"""Tests for the rate limiter."""

import asyncio

import pytest

from collector import rate_limit
from collector.rate_limit import RateLimiter


def test_requests_are_spread_out(monkeypatch: pytest.MonkeyPatch) -> None:
    """At 2 per second, three calls at the same moment start 0.5 s apart."""
    waits: list[float] = []

    async def fake_sleep(seconds: float) -> None:
        waits.append(seconds)

    monkeypatch.setattr(rate_limit.asyncio, "sleep", fake_sleep)
    monkeypatch.setattr(rate_limit.time, "monotonic", lambda: 100.0)
    limiter = RateLimiter(requests_per_second=2)

    async def three_calls() -> None:
        for _ in range(3):
            await limiter.wait()

    asyncio.run(three_calls())

    assert waits == [0.0, 0.5, 1.0]
