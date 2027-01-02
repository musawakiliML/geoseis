# Station summaries and gaps

!!! note "Unreleased in v0.1.0"
    Station summaries now group waveform records
    using full NSLC identity.

## Single-station summaries

```python
stations = inventory.build_stations()

station = stations[("LK", "LKG04")]

counts = station.get_size()
summary = station.get_aggregate()
coverage = station.get_coverage()

print(summary)
```

The station mapping is keyed by network and station.

Individual summary groups use network, station,
location and channel.

### Access a specific channel

```python
summary.loc[("LK", "LKG04", "", "HHZ")]
```

An empty location code is valid. Missing NSLC
columns or null identifiers raise ValueError.

## Dataset-wide summaries

```python
all_counts = station.get_stations_size()
all_summary = station.get_stations_aggregate()
all_coverage = station.get_stations_coverage()
```

Call these methods once on any StationData object
from the same dataset.

## Understanding the results

| Column | Meaning |
| --- | --- |
| `files` | Number of trace records, not distinct paths. |
| `start` | Earliest sample timestamp. |
| `end` | Latest sample timestamp. |
| `sampling_rate` | Distinct recorded sampling rates in Hz. |
| `total_samples` | Sum of reported trace sample counts. |

Aggregate tables and count Series use a four-level
NSLC MultiIndex.

Coverage tables store NSLC identifiers as ordinary
DataFrame columns.

## Coverage versus availability

Recording start and end times represent bounding
intervals. They do not establish uninterrupted recording.

Gaps may occur within those intervals, while overlapping
records can inflate sample counts.

```python
station.check_gaps()
```

The current gap-checking method logs gap and overlap
counts and returns None. Structured gap and recording
availability analysis will be introduced separately.

See the [StationData reference](../reference/station-data.md).
