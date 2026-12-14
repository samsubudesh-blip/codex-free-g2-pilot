"""A synthetic fixture for validating the Issue-to-draft workflow."""
from datetime import datetime, timezone


def utc_minute(value: datetime) -> str:
    """Format an aware timestamp as an ISO timestamp rounded down to a minute."""
    if value.tzinfo is None or value.utcoffset() is None:
        raise ValueError("An aware timestamp is required")
    return value.astimezone(timezone.utc).replace(second=0, microsecond=0).isoformat()
