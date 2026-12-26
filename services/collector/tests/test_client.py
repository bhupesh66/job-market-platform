"""Tests for the JobTech client, with a fake website that fails on purpose."""

import asyncio
from typing import Any

import httpx
import pytest

from collector.client import JobTechClient
from collector.errors import JobTechRequestError, JobTechTemporaryError
from collector.rate_limit import RateLimiter
from collector.retry import RetryPolicy

MAX_ATTEMPTS = 3
TIMEOUT = "timeout"


class FakeWebsite:
    """Gives the planned answers one by one and counts the requests."""

    def __init__(self, answers: list[int | str]) -> None:
        self.answers = answers
        self.requests = 0

    def __call__(self, request: httpx.Request) -> httpx.Response:
        """Answer one request."""
        answer = self.answers[self.requests]
        self.requests += 1
        if isinstance(answer, str):
            raise httpx.ReadTimeout("too slow", request=request)
        return httpx.Response(answer, json={"hits": []})


def fetch(website: FakeWebsite) -> dict[str, Any]:
    """Fetch one page from the fake website, without real waiting."""

    async def run() -> dict[str, Any]:
        async with JobTechClient(
            "https://example.com",
            timeout_seconds=1,
            retry_policy=RetryPolicy(MAX_ATTEMPTS, first_wait_seconds=0),
            rate_limiter=RateLimiter(requests_per_second=1000),
            transport=httpx.MockTransport(website),
        ) as client:
            return await client.fetch_page("any", limit=10)

    return asyncio.run(run())


@pytest.mark.parametrize("problem", [TIMEOUT, 429, 500, 503])
def test_temporary_problem_is_tried_again(problem: int | str) -> None:
    """One temporary failure, then success: we still get the page."""
    website = FakeWebsite([problem, 200])

    assert fetch(website) == {"hits": []}
    assert website.requests == 2


def test_wrong_request_is_not_tried_again() -> None:
    """A 400 is our own mistake, so we stop after one request."""
    website = FakeWebsite([400, 200])

    with pytest.raises(JobTechRequestError, match="400"):
        fetch(website)
    assert website.requests == 1


def test_gives_up_after_the_last_attempt() -> None:
    """When the website keeps failing, we stop and raise the error."""
    website = FakeWebsite([503] * 10)

    with pytest.raises(JobTechTemporaryError, match="503"):
        fetch(website)
    assert website.requests == MAX_ATTEMPTS
