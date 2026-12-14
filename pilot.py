"""A synthetic fixture for validating the Issue-to-draft workflow."""
from datetime import datetime, timezone


def utc_minute(value: datetime) -> str:
    """Format an aware timestamp as an ISO timestamp rounded down to a minute."""
    if not isinstance(value, datetime) or value.tzinfo is None or value.utcoffset() is None:
        raise ValueError("An aware timestamp is required")
    return value.replace(second=0, microsecond=0).isoformat()
