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
| `get_size()` | Series indexed by station/channel, counting records. |
| `get_aggregate()` | DataFrame indexed by station/channel; columns files, start, end, sampling_rate, total_samples. |
| `get_coverage()` | DataFrame with station, channel, start, end, files. |
| `get_stations_size()` | Series of record counts across all_metadata. |
| `get_stations_aggregate()` | DataFrame of aggregates across all_metadata. |
| `get_stations_coverage()` | DataFrame with station, channel, starts (plural in v0.0.1), end, files. |
| `check_gaps()` | None; logs gap/overlap counts. |

Methods aggregate by station/channel, not location or full NSLC identity. Time ranges are bounding intervals and do not measure actual availability. See [station summaries](../user-guide/station-summaries.md).
