# Lady Knox Geyser

The package originated from exploration of seismic recordings collected at Lady Knox Geyser, Rotorua, New Zealand. The September 2026 experiment included four seismic stations (LKG01–LKG04), three-component seismic channels and an acoustic channel.

The following pattern illustrates how to use the current API against a local archive. It does not distribute the field data or assert that the exact directory layout is universal.

```python
from pathlib import Path
from geoseis.configs.configs import GeoSeisSettings
from geoseis.io.dataset_inventory import DatasetInventory

root = Path("/path/to/lady-knox").resolve()
inventory = DatasetInventory(GeoSeisSettings(
    PROJECT_ROOT=root,
    RAW_DATA_DIR=root / "waveforms",
    RAW_DIR=root / "metadata",
))
stations = inventory.build_stations()
for key, station in stations.items():
    print(key)
    print(station.get_aggregate())
    print(station.check_gaps())
    print(station.get_availability())

channels = inventory.build_channels()
print(channels.get_info())
```

Inventory and availability analysis operate on trace
headers without decoding waveform samples.

Disk I/O is still required during initial file inspection.
Header-based analysis does not validate individual
waveform sample values.

Future case studies will extend this workflow to data quality, response correction and spectral analysis, then assess transfer to Ruapehu. These are not implemented in the current release.
