"""Tries a call again when it fails with a temporary error."""

import logging
from collections.abc import Awaitable, Callable
from typing import TypeVar

from tenacity import (
    AsyncRetrying,
    RetryCallState,
    retry_if_exception_type,
    stop_after_attempt,
    wait_exponential,
)

from collector.errors import JobTechTemporaryError

logger = logging.getLogger(__name__)
T = TypeVar("T")


class RetryPolicy:
    """How often to try, and how long to wait in between (1 s, 2 s, 4 s ...)."""

    def __init__(
        self,
        max_attempts: int,
        first_wait_seconds: float = 1.0,
        max_wait_seconds: float = 30.0,
    ) -> None:
        self._max_attempts = max_attempts
        self._wait = wait_exponential(
            multiplier=first_wait_seconds, max=max_wait_seconds
        )

    async def run(self, call: Callable[[], Awaitable[T]]) -> T:
        """Run the call; after the last failed attempt, raise its error."""
        retrying = AsyncRetrying(
            retry=retry_if_exception_type(JobTechTemporaryError),
            stop=stop_after_attempt(self._max_attempts),
            wait=self._wait,
            before_sleep=self._log_retry,
            reraise=True,
        )

        async def attempt() -> T:
            return await call()  # await here, so tenacity sees the error

        return await retrying(attempt)

    def _log_retry(self, state: RetryCallState) -> None:
        """Write one warning before each wait."""
        error = state.outcome.exception() if state.outcome else None
        logger.warning(
            "Attempt %d of %d failed: %s. Trying again in %.0f s",
            state.attempt_number,
            self._max_attempts,
            error,
            state.upcoming_sleep,
        )
