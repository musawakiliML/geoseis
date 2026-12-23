# Configuration

GeoSeis uses `GeoSeisSettings` to locate waveforms and supporting metadata.

## Explicit paths (recommended for notebooks)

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
```

The directories should exist before using `inventory.get_dir_and_check()`.

## Environment configuration

Create a `.env` in the current working directory (or set shell environment variables):

```dotenv
GEOSEIS_PROJECT_ROOT=/absolute/path/to/project
GEOSEIS_RAW_DATA_DIR=/absolute/path/to/project/waveforms
GEOSEIS_RAW_DIR=/absolute/path/to/project/metadata
```

| Field | Purpose |
| --- | --- |
| `PROJECT_ROOT` | Project directory |
| `RAW_DATA_DIR` | Waveform directory |
| `RAW_DIR` | StationXML and station CSV directory |

Explicit fields take precedence over environment values, which take precedence over `.env` and defaults. All three fields are `pathlib.Path` objects. In v0.0.1 the default root is derived from the package location; changing `PROJECT_ROOT` alone does not recompute the other two paths. Set all three explicitly.

Never commit your private `.env` or raw research data.

See [GeoSeisSettings](../reference/settings.md).
