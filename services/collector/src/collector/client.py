import logging
from types import TracebackType
from typing import Any, Self

import httpx

logger = logging.getLogger(__name__)


class JobTechError(Exception):
    """Raised when a call to the JobTech API fails."""


class JobTechClient:
    """Small wrapper around httpx for the JobTech search endpoint."""

    def __init__(self, base_url: str, timeout_seconds: float = 10.0) -> None:
        self._client = httpx.AsyncClient(base_url=base_url, timeout=timeout_seconds)

    async def fetch_page(
        self, query: str, limit: int, offset: int = 0
    ) -> dict[str, Any]:
        """Fetch one page of search results as a dict."""

        params: dict[str, str | int] = {"q": query, "limit": limit, "offset": offset}
        try:
            response = await self._client.get("/search", params=params)
            response.raise_for_status()

        except httpx.HTTPStatusError as exc:
            status = exc.response.status_code
            logger.error("JobTech returned HTTP %s for %s", status, exc.request.url)
            raise JobTechError(f"JobTech returned HTTP {status}") from exc

        except httpx.RequestError as exc:
            logger.error("Could not reach JobTech: %s", exc)
            raise JobTechError("Could not reach JobTech") from exc

        data: dict[str, Any] = response.json()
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
