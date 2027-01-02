# Synthetic dataset example

Run this example without a field archive. It creates two short MiniSEED files for the same synthetic station, with a deliberate one-second gap. It requires only GeoSeis and its runtime dependencies.

```python
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
from obspy import Trace, UTCDateTime
from geoseis.configs.configs import GeoSeisSettings
from geoseis.io.dataset_inventory import DatasetInventory

with TemporaryDirectory() as directory:
    root = Path(directory)
    waveforms = root / "waveforms"
    metadata = root / "metadata"
    waveforms.mkdir()
    metadata.mkdir()

    for i, offset in enumerate((0, 11)):
        trace = Trace(
            data=np.arange(100, dtype=np.int32),
            header={
                "network": "XX",
                "station": "TEST",
                "location": "",
                "channel": "HHZ",
                "sampling_rate": 10.0,
                "starttime": UTCDateTime("2026-01-01") + offset,
            },
        )
        trace.write(str(waveforms / f"segment_{i}.miniseed"), format="MSEED")

    inventory = DatasetInventory(GeoSeisSettings(
        PROJECT_ROOT=root,
        RAW_DATA_DIR=waveforms,
        RAW_DIR=metadata,
    ))
    files = inventory.find_all_files()
    stations = inventory.build_stations(files)
    station = stations[("XX", "TEST")]

    assert len(files) == 2
    assert station.get_aggregate().iloc[0]["total_samples"] == 200
    print(station.get_aggregate())
    print(station.get_coverage())
    print(station.check_gaps())
    print(station.get_availability())
```

Expected results:

- Two waveform records.
- 200 samples at 10 Hz.
- One gap of 1 second.
- An observed span of 21 seconds.
- Unique recorded duration of 20 seconds.
- Recording availability of approximately 95.24%.

All generated files are temporary. This example does not require external data or a StationXML response.
