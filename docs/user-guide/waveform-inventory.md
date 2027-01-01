# Waveform inventory

A seismic archive often contains many files and multiple trace records per file. GeoSeis provides a consistent starting point for checking what is present.

## Discover Waveform files

!!! note "Updated in new released v0.0.2"
    These enhancements are available in the development
    checkout, not in the published v0.0.1 package.

By default, GeoSeis recursively searches the configured
waveform directory for files with the following extensions:

- `.miniseed`
- `.mseed`
- `.msd`

File extension matching is case-insensitive, and the
returned paths are sorted.

### Default discovery

```python
files = inventory.find_all_files()
```

### Discover a specific extension

```python
files = inventory.find_all_files(".mseed")
```

The leading dot is optional.

### Discover multiple extensions

```python
files = inventory.find_all_files(
    [".miniseed", ".msd"]
)
```

### Specify a custom source directory

```python
from pathlib import Path

files = inventory.find_all_files(
    source_dir=Path("/path/to/waveforms")
)
```

### Error handling

| Exception | Cause |
| --- | --- |
| `FileNotFoundError` | Source directory does not exist. |
| `NotADirectoryError` | Source path is not a directory. |
| `ValueError` | Empty extension selection. |

If a valid directory contains no matching files, an empty
list is returned.

### Limitations

File discovery uses filename extensions. It does not
validate waveform contents or load waveform samples.

## Example code

```python
files = inventory.find_all_files()
# Or, explicitly select a different suffix:
mseed_files = inventory.find_all_files(file_extension=".mseed")

if files:
    stream, first_trace = inventory.read_single_file_and_traces(files)
    rows = inventory.inspect_file(files[0])

metadata = inventory.inspect_files_dataframe(files)
print(metadata.head())
```

These examples assume `inventory` is configured as in the [quickstart](../getting-started/quick-start.md).

## Metadata schema

Each row represents a trace record, not necessarily a unique file.

| Column | Meaning |
| --- | --- |
| `file` | Path relative to RAW_DATA_DIR |
| `network`, `station`, `channel` | Trace identifiers |
| `starttime`, `endtime` | ObsPy UTCDateTime values, first and last sample |
| `sampling_rate` | Samples per second (Hz) |
| `number_of_samples` | Trace sample count |
| `duration_time` | Last minus first sample time, in seconds |
| `encoding` | MiniSEED encoding, when present |

!!! warning "Current limitations"
    Inspection reads complete waveform data, not just headers. The location code is not recorded. Paths outside RAW_DATA_DIR cannot be relativized by inspect_file(). Non-MiniSEED traces may not have the required MiniSEED metadata. Empty input returns an empty DataFrame without a fixed schema.

See [DatasetInventory](../reference/dataset-inventory.md).
