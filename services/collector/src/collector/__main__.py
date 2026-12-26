import logging
from datetime import UTC, datetime
from typing import Any

from dotenv import load_dotenv
from pydantic import ValidationError

from collector.client import JobTechClient, JobTechError
from collector.config import Settings
from collector.models import JobAd

logger = logging.getLogger(__name__)
QUERY = "data engineer"
PAGE_SIZE = 10
PRINT_COUNT = 3


def parse_ads(raw: dict[str, Any], fetched_at: datetime) -> list[JobAd]:
    """Turn raw hits into JobAd objects; skip and log the ones that fail."""

    ads: list[JobAd] = []
    for hit in raw.get("hits", []):
        try:
            ads.append(JobAd.from_hit(hit, fetched_at))
        except ValidationError as exc:
            logger.warning("Skipping ad %s: %s", hit.get("id"), exc)
    return ads


def main() -> None:
    """Fetch one page, parse it and print a few ads."""

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )
    load_dotenv()
    settings = Settings.from_env()
    fetched_at = datetime.now(UTC)
    try:
        with JobTechClient(
            settings.jobtech_api_base, settings.timeout_seconds
        ) as client:
            raw = client.fetch_page(QUERY, PAGE_SIZE)

    except JobTechError:
        logger.error("Giving up: no ads were fetched")
        raise SystemExit(1) from None
    ads = parse_ads(raw, fetched_at)
    logger.info("Parsed %d of %d ads", len(ads), len(raw.get("hits", [])))
    for ad in ads[:PRINT_COUNT]:
        print(ad)


if __name__ == "__main__":
    main()
