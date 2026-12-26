from datetime import datetime
from typing import Any

from pydantic import BaseModel


def _nested(hit: dict[str, Any], key: str, field: str) -> str | None:
    """Return hit[key][field], or None when that part is missing or null."""
    part = hit.get(key)
    if not isinstance(part, dict):
        return None
    return part.get(field)


class JobAd(BaseModel):
    """One job ad, flattened to match schemas/ad.avsc."""

    id: str
    headline: str
    description: str | None = None
    employer_name: str | None = None
    occupation: str | None = None
    occupation_field: str | None = None
    employment_type: str | None = None
    municipality: str | None = None
    region: str | None = None
    publication_date: datetime
    application_deadline: datetime | None = None
    webpage_url: str | None = None
    removed: bool = False
    fetched_at: datetime

    @classmethod
    def from_hit(cls, hit: dict[str, Any], fetched_at: datetime) -> "JobAd":
        """Build a JobAd from one raw hit of the JobTech API."""
        return cls.model_validate(
            {
                "id": hit.get("id"),
                "headline": hit.get("headline"),
                "description": _nested(hit, "description", "text"),
                "employer_name": _nested(hit, "employer", "name"),
                "occupation": _nested(hit, "occupation", "label"),
                "occupation_field": _nested(hit, "occupation_field", "label"),
                "employment_type": _nested(hit, "employment_type", "label"),
                "municipality": _nested(hit, "workplace_address", "municipality"),
                "region": _nested(hit, "workplace_address", "region"),
                "publication_date": hit.get("publication_date"),
                "application_deadline": hit.get("application_deadline"),
                "webpage_url": hit.get("webpage_url"),
                "removed": hit.get("removed", False),
                "fetched_at": fetched_at,
            }
        )
