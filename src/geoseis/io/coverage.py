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

def analyze_intervals(
    metadata: pd.DataFrame,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Return discontinuities and observed-span availability by NSLC.

    Args:
        metadata (pd.DataFrame): DataFrame containing trace metadata.

    Returns:
        tuple[pd.DataFrame, pd.DataFrame]: A tuple containing two DataFrames:
            - The first DataFrame contains the analyzed intervals with columns:
                ['network', 'station', 'location', 'channel', 'start', 'end', 'duration_s']
            - The second DataFrame contains the availability summary with columns:
                ['network', 'station', 'location', 'channel', 'start', 'end',
                 'span_s', 'covered_s', 'gap_s', 'overlap_s', 'gap_count',
                 'overlap_count', 'availability_pct']
    """
    
    required = {
        "starttime",
        "sampling_rate",
        "number_of_samples"
    }
    
    missing = required - set(metadata.columns)
    
    if missing:
        raise ValueError(
            f"Missing waveform columns: {sorted(missing)}"
        )
    
    events = []
    summaries = []
    
    for key, group in _group_by_nslc(metadata):
        
        identity = dict(zip(NSLC_COLUMNS, key))
        intervals = _trace_intervals(group)
        
        if not intervals:
            continue
        
        first, frontier = intervals[0]
        
        gap_ns = 0
        overlap_ns = 0
        gap_count = 0
        overlap_count = 0
        
        def add_event(kind, start, end):
            events.append({
                **identity,
                "kind": kind,
                "start": _utc_timestamp(start),
                "end": _utc_timestamp(end),
                "duration_s": (
                    (end - start) / NS_PER_SECOND
                ), 
            }
            )
            
        # Detect Gaps and Overlaps
        for start, end in intervals[1:]:

            if start > frontier:

                add_event("gap", frontier, start)

                gap_ns += start - frontier
                gap_count += 1

            elif start < frontier:

                overlap_end = min(frontier, end)

                add_event(
                    "overlap",
                    start,
                    overlap_end,
                )

                overlap_ns += overlap_end - start
                overlap_count += 1

            frontier = max(frontier, end)

        # Calculate waveform availability.

        span_ns = frontier - first
        covered_ns = span_ns - gap_ns

        summaries.append({
            **identity,
            "start": _utc_timestamp(first),
            "end": _utc_timestamp(frontier),
            "span_s": span_ns / NS_PER_SECOND,
            "covered_s": covered_ns / NS_PER_SECOND,
            "gap_s": gap_ns / NS_PER_SECOND,
            "overlap_s": overlap_ns / NS_PER_SECOND,
            "gap_count": gap_count,
            "overlap_count": overlap_count,
            "availability_pct": (
                100 * covered_ns / span_ns
            ),
        })

    return (
        pd.DataFrame(
            events,
            columns=EVENT_COLUMNS,
        ),
        pd.DataFrame(
            summaries,
            columns=AVAILABILITY_COLUMNS,
        ),
    )