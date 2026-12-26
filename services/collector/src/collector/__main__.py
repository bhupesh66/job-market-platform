import asyncio
import logging
from datetime import UTC, datetime
from typing import Any

from pydantic import ValidationError

from collector.client import JobTechClient
from collector.config import Settings
from collector.errors import JobTechError
from collector.models import JobAd
from collector.rate_limit import RateLimiter
from collector.retry import RetryPolicy
from collector.storage import save_ads

logger = logging.getLogger(__name__)
QUERY = "utvecklare"  # Swedish for "developer"
PAGE_SIZE = 100  # the most JobTech allows per page
MAX_ADS = 1000
PRINT_COUNT = 3


async def fetch_all_hits(client: JobTechClient, query: str) -> list[dict[str, Any]]:
    """Fetch page after page until we have MAX_ADS hits or no ads are left."""

    all_hits: list[dict[str, Any]] = []
    for offset in range(0, MAX_ADS, PAGE_SIZE):
        raw = await client.fetch_page(query, PAGE_SIZE, offset)
        hits = raw.get("hits", [])
        all_hits.extend(hits)
        logger.info("Fetched %d ads so far", len(all_hits))
        if len(hits) < PAGE_SIZE:  # a page that is not full is the last one
            break
    return all_hits


def parse_ads(hits: list[dict[str, Any]], fetched_at: datetime) -> list[JobAd]:
    """Turn raw hits into JobAd objects; skip and log the ones that fail."""

    ads: list[JobAd] = []
    for hit in hits:
        try:
            ads.append(JobAd.from_hit(hit, fetched_at))
        except ValidationError as exc:
            logger.warning("Skipping ad %s: %s", hit.get("id"), exc)
    return ads


def load_settings() -> Settings:
    """Read the settings, or stop with a clear message if one is wrong."""

    try:
        return Settings()  # type: ignore[call-arg]  # values come from .env
    except ValidationError as exc:
        for error in exc.errors():
            name = str(error["loc"][0]).upper()
            logger.error("Problem with setting %s: %s", name, error["msg"])
        raise SystemExit(1) from None


async def collect(settings: Settings) -> list[dict[str, Any]]:
    """Open the client, fetch all the pages and close the client again."""

    async with JobTechClient(
        base_url=str(settings.jobtech_api_base),
        timeout_seconds=settings.jobtech_timeout_seconds,
        retry_policy=RetryPolicy(settings.jobtech_max_attempts),
        rate_limiter=RateLimiter(settings.jobtech_requests_per_second),
    ) as client:
        return await fetch_all_hits(client, QUERY)


def main() -> None:
    """Fetch the ads, parse them, save them and print a few."""

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )
    settings = load_settings()
    fetched_at = datetime.now(UTC)
    try:
        hits = asyncio.run(collect(settings))
    except JobTechError as exc:
        logger.error("Giving up, no ads were saved: %s", exc)
        raise SystemExit(1) from None
    ads = parse_ads(hits, fetched_at)
    logger.info("Parsed %d of %d ads", len(ads), len(hits))
    save_ads(ads, settings.ads_output_path)
    logger.info("Saved %d ads to %s", len(ads), settings.ads_output_path)
    for ad in ads[:PRINT_COUNT]:
        print(ad)


if __name__ == "__main__":
    main()
