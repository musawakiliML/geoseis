# DatasetInventory

`geoseis.io.dataset_inventory.DatasetInventory(settings)`

The entry point for waveform discovery, station grouping, StationXML inspection and station geometry.

## Methods

| Method | Returns / behavior |
| --- | --- |
| `get_dir_and_check()` | Validates configured paths exist, logs directory contents and returns settings. Missing paths raise FileNotFoundError. |
| `find_all_files(file_extension=None, source_dir=None)` | Recursively discovers waveform files. Supports single or multiple suffixes. Defaults to `.miniseed`, `.mseed` and `.msd` with case-insensitive matching. Returns a sorted list of `Path` objects. (Unreleased v0.1.0.) |
| `read_single_file_and_traces(file)` | Tuple (ObsPy Stream, first Trace). Expects a nonempty indexable collection of paths; uses only item 0. Empty input raises FileNotFoundError. |
| `inspect_file(file_path)` | Returns a list of trace metadata dictionaries using header-only reading, including full NSLC identity. External paths are absolute and encoding may be None. |
| `inspect_files_dataframe(all_files)` | Combines waveform headers into a pandas DataFrame with consistent columns, including empty datasets. |
| `inspect_stationXML(folder_path, extension=".xml", all=True, station_name=None)` | List of ObsPy inventories when all=True; one Inventory when all=False and exactly one filename matches. Missing XML or station raises FileNotFoundError; missing name or ambiguity raises ValueError. |
| `inspect_stations(file_name)` | pandas DataFrame read from a CSV in RAW_DIR. |
| `inspect_station_geometry(locations)` | Logs pairwise surface distances and azimuths; returns None. |
| `build_stations(all_files=None)` | Mapping keyed by (network, station); values are StationData. Discovers default files if None; empty mapping if no metadata. |
| `build_channels(folder_path=None)` | ChannelData wrapping StationXML inventories. Defaults to RAW_DIR. |

The object also exposes settings through attribute delegation.

## Example

```python
from geoseis.io.dataset_inventory import DatasetInventory
from geoseis.configs.configs import GeoSeisSettings

inventory = DatasetInventory(GeoSeisSettings())
files = inventory.find_all_files()
print(inventory.inspect_files_dataframe(files))
```

Configure the paths first. See the [waveform metadata schema](../user-guide/waveform-inventory.md) and [station geometry guide](../user-guide/station-geometry.md).
