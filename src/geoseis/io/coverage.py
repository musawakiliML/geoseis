""" Header-based wavefotm continuity and availability coverage """

from math import isfinite
from numbers import Integral

import pandas as pd
from obspy import UTCDateTime

# Define a Reusable NSLC constants
NSLC_COLUMNS = [
    "network",
    "station",
    "location",
    "channel",
]

EVENT_COLUMNS = NSLC_COLUMNS + [
    "kind",
    "start",
    "end",
    "duration_s",
]

AVAILABILITY_COLUMNS = NSLC_COLUMNS + [
    "start",
    "end",
    "span_s",
    "covered_s",
    "gap_s",
    "overlap_s",
    "gap_count",
    "overlap_count",
    "availability_pct",
]

NS_PER_SECOND = 1_000_000_000

# Create Grouping helper function based on the NSLC_COLUMNS for station and channel grouping
def _group_by_nslc(metadata: pd.DataFrame):
    """Group trace records by complete seismic source identity."""
    
    # Check missing columns and raise ValueError if any are missing
    missing = set(NSLC_COLUMNS) - set(metadata.columns)
    
    if missing:
        raise ValueError(
            f"Missing NSLC columns in metadata:{sorted(missing)}"
        )
    
    if metadata[NSLC_COLUMNS].isna().any().any():
        raise ValueError(
            "NSLC identifiers must not contain missing values"
        )
    
    return metadata.groupby(NSLC_COLUMNS, sort=True)

def _timestamp_ns(value) -> int:
    """ Convert a timestamp to nanoseconds since epoch.

    Args:
        value (Union[UTCDateTime, pd.Timestamp, Integral]): The timestamp to convert.

    Returns:
        int: The timestamp in nanoseconds since epoch.
    """
    
    if isinstance(value, UTCDateTime):
        return value.ns
    
    timestamp = pd.Timestamp(value)
    
    if pd.isna(timestamp) or timestamp.tzinfo is None:
        raise ValueError("Timestamp must be timezone-aware and not NaT.")
    
    return timestamp.value  # This returns the timestamp in nanoseconds since epoch

def _utc_timestamp(value: int) -> pd.Timestamp:
    """Convert nanoseconds since epoch to a UTC timestamp."""
    
    return pd.Timestamp(value, unit='ns', tz='UTC')

def _trace_intervals(
    group: pd.DataFrame,
) -> list[tuple[int, int]]:
    """Construct sorted, half-open intervals from trace headers."""

    intervals = []

    for row in group.itertuples(index=False):

        npts = row.number_of_samples
        rate = float(row.sampling_rate)

        if (
            isinstance(npts, bool)
            or not isinstance(npts, Integral)
            or npts < 0
        ):
            raise ValueError(
                "number_of_samples must be a nonnegative integer"
            )

        if not isfinite(rate) or rate <= 0:
            raise ValueError(
                "sampling_rate must be finite and positive"
            )

        if npts == 0:
            continue

        start = _timestamp_ns(row.starttime)

        duration = round(
            npts / rate * NS_PER_SECOND
        )

        if duration <= 0:
            raise ValueError(
                "Trace duration is below nanosecond resolution"
            )

        intervals.append(
            (start, start + duration)
        )

    return sorted(intervals)