"""Talks to the JobTech website."""

from http import HTTPStatus
from types import TracebackType
from typing import Any, Self

import httpx

from collector.errors import JobTechRequestError, JobTechTemporaryError
from collector.rate_limit import RateLimiter
from collector.retry import RetryPolicy


class JobTechClient:
    """Small wrapper around httpx for the JobTech search endpoint."""

    def __init__(
        self,
        base_url: str,
        timeout_seconds: float,
        retry_policy: RetryPolicy,
        rate_limiter: RateLimiter,
        transport: httpx.AsyncBaseTransport | None = None,  # tests pass a fake one
    ) -> None:
        self._client = httpx.AsyncClient(
            base_url=base_url, timeout=timeout_seconds, transport=transport
        )
        self._retry_policy = retry_policy
        self._rate_limiter = rate_limiter

    async def fetch_page(
        self, query: str, limit: int, offset: int = 0
    ) -> dict[str, Any]:
        """Fetch one page of search results, trying again if it fails."""
        params: dict[str, str | int] = {"q": query, "limit": limit, "offset": offset}
        return await self._retry_policy.run(lambda: self._fetch_once(params))

    async def _fetch_once(self, params: dict[str, str | int]) -> dict[str, Any]:
        """Make one request and turn any problem into one of our own errors."""
        await self._rate_limiter.wait()
        try:
            response = await self._client.get("/search", params=params)
            response.raise_for_status()
            data: dict[str, Any] = response.json()
        except httpx.HTTPStatusError as exc:
            status = exc.response.status_code
            message = f"JobTech returned HTTP {status}"
            if _is_temporary(status):
                raise JobTechTemporaryError(message) from exc
            raise JobTechRequestError(message) from exc
        except httpx.TransportError as exc:  # timeout or no connection
            reason = str(exc) or type(exc).__name__
            raise JobTechTemporaryError(f"Could not reach JobTech: {reason}") from exc
        except (httpx.RequestError, ValueError) as exc:
            raise JobTechRequestError("JobTech sent an unreadable answer") from exc
        return data

    async def close(self) -> None:
        """Close the underlying connection pool."""
        await self._client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> None:
        await self.close()


def _is_temporary(status: int) -> bool:
    """Return True for 429 (too many requests) and 5xx (website problem)."""
    return (
        status == HTTPStatus.TOO_MANY_REQUESTS
        or status >= HTTPStatus.INTERNAL_SERVER_ERROR
    )
