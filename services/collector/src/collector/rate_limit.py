"""Keeps a small gap between requests, to be polite to the website."""

import asyncio
import time


class RateLimiter:
    """Allows at most a fixed number of requests per second."""

    def __init__(self, requests_per_second: float) -> None:
        self._gap_seconds = 1 / requests_per_second
        self._next_start = 0.0

    async def wait(self) -> None:
        """Wait until the next request may start."""
        now = time.monotonic()
        start = max(now, self._next_start)
        # book the slot before sleeping, so two callers never get the same one
        self._next_start = start + self._gap_seconds
        await asyncio.sleep(start - now)
