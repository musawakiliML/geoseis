# Quickstart

This workflow assumes you have MiniSEED and optional StationXML files locally. For a self-contained demonstration, use the [synthetic example](../examples/synthetic-dataset.md).

```python
from pathlib import Path
from geoseis.configs.configs import GeoSeisSettings
from geoseis.io.dataset_inventory import DatasetInventory

root = Path("/path/to/project").resolve()
settings = GeoSeisSettings(
    PROJECT_ROOT=root,
    RAW_DATA_DIR=root / "waveforms",
    RAW_DIR=root / "metadata",
)
inventory = DatasetInventory(settings)

files = inventory.find_all_files()
stations = inventory.build_stations(files)

print(list(stations))
for key, station in stations.items():
    print(key)
    print(station.get_aggregate())
    print(station.get_coverage())
```

If your files end in `.mseed`, call `inventory.find_all_files(".mseed")` instead. Files should be under the configured raw data directory.

If you have StationXML files:

```python
channels = inventory.build_channels()
print(channels.get_info())
```

Station summaries represent observed records, not guaranteed uninterrupted recordings.

## MiniSEED Extensions

In the v0.1.0 development checkout, default waveform
discovery supports `.miniseed`, `.mseed` and `.msd`
extensions with case-insensitive matching.

To restrict discovery to a specific extension:

```python
files = inventory.find_all_files(".mseed")
```

In the published v0.0.1 release, `.mseed` files must
still be requested explicitly.

Next: [waveform inventory](../user-guide/waveform-inventory.md), [station summaries](../user-guide/station-summaries.md), and [StationXML](../user-guide/stationxml.md).
