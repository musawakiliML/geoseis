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

## Gaps and overlaps

GeoSeis detects temporal discontinuities using waveform
headers without loading decoded waveform samples.

```python
events = station.check_gaps()

print(events)

gaps = events[events["kind"] == "gap"]
overlaps = events[events["kind"] == "overlap"]
```

Recording intervals are grouped by full NSLC identity.

Each trace is represented as a half-open interval:

`[starttime, starttime + number_of_samples / sampling_rate)`

The endpoint is exclusive, unlike the last sample
timestamp returned by waveform coverage summaries.

### Result schema

| Column | Description |
| --- | --- |
| `network` | Network code. |
| `station` | Station code. |
| `location` | Location code. |
| `channel` | Channel code. |
| `kind` | Gap or overlap. |
| `start` | Beginning of the discontinuity in UTC. |
| `end` | Exclusive end of the discontinuity in UTC. |
| `duration_s` | Duration in seconds. |

An empty DataFrame indicates no reported discontinuities.

### Timing tolerance

```python
events = station.check_gaps(tolerance_s=1e-6)
```

This excludes events of one microsecond or less
from the returned report.

The tolerance does not modify availability calculations.

## Waveform availability

GeoSeis calculates waveform availability using unique
recorded duration within each channel's observed span.

```python
availability = station.get_availability()

print(
    availability[
        ["channel", "availability_pct"]
    ]
)
```

### Dataset-wide availability

```python
all_availability = station.get_stations_availability()

print(all_availability)
```

### Availability metrics

| Column | Description |
| --- | --- |
| `start` | First recorded sample timestamp. |
| `end` | Exclusive endpoint of the observed span. |
| `span_s` | Total observed recording span. |
| `covered_s` | Unique recorded duration. |
| `gap_s` | Missing duration within the observed span. |
| `overlap_s` | Redundant recorded duration. |
| `gap_count` | Number of gap events. |
| `overlap_count` | Number of overlap events. |
| `availability_pct` | Percentage of the observed span covered. |

Repeated overlaps contribute repeatedly to redundant duration.

Availability counts include all detected events
regardless of the gap-reporting tolerance.

Zero-sample records contribute no coverage.
Groups containing only zero-sample records are omitted.

!!! warning "Interpretation"
    Availability is measured within each channel's
    observed recording span.

    Missing periods before or after that span and
    entirely absent channels are not measured.

    High availability does not establish signal quality,
    instrument health or clock accuracy.

See the [StationData reference](../reference/station-data.md).