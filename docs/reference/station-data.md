# StationData

`geoseis.io.dataset_inventory.StationData`

A dataclass returned by DatasetInventory.build_stations.

| Field | Type |
| --- | --- |
| network | str |
| code | str |
| files | list of pathlib.Path |
| metadata | pandas DataFrame (one station) |
| all_metadata | pandas DataFrame (whole dataset) |
| settings | GeoSeisSettings |

## Methods

| Method | Return |
| --- | --- |
| `get_size()` | NSLC-indexed Series of trace-record counts for one station. |
| `get_aggregate()` | NSLC-indexed DataFrame containing record counts, timestamps, sampling rates and total samples. |
| `get_coverage()` | DataFrame containing NSLC, start, end and files. |
| `get_stations_size()` | NSLC-indexed counts across all stations. |
| `get_stations_aggregate()` | NSLC-indexed summaries across all stations. |
| `get_stations_coverage()` | Dataset-wide coverage bounds with the same schema as get_coverage(). |
| `check_gaps()` | None; logs gap and overlap counts. |

## Migration from v0.0.1

Summary indices now contain four NSLC components
rather than station and channel alone.

The dataset-wide coverage column `starts` is now
named `start`.

The `files` column represents trace-record counts.

Recording bounds do not measure actual availability.

Methods aggregate by station/channel, not location or full NSLC identity. Time ranges are bounding intervals and do not measure actual availability. See [station summaries](../user-guide/station-summaries.md).
