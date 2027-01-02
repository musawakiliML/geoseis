# Waveform inventory

A seismic archive often contains many files and multiple trace records per file. GeoSeis provides a consistent starting point for checking what is present.

## Discover Waveform files

!!! note "Updated in Unreleased v0.1.0"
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

## Inspect waveform headers

!!! note "Unreleased in v0.1.0"
    Metadata inspection uses ObsPy's head-only mode
    in the development checkout.

GeoSeis inspects waveform metadata without loading
decoded waveform sample arrays into memory.

```python
files = inventory.find_all_files()

if files:
    rows = inventory.inspect_file(files[0])
    print(rows)

metadata = inventory.inspect_files_dataframe(files)
print(metadata.head())
```

The following metadata remain accessible:

- Network, station and channel codes
- Recording start and end times
- Sampling rate
- Number of samples
- Recording duration
- MiniSEED encoding, when available

Files inside the configured raw data directory use
relative paths. External files retain absolute paths.

### Reading waveform samples

When actual waveform data are required for plotting or
signal processing, use:

```python
if files:
    stream, trace = inventory.read_single_file_and_traces(
        files
    )
```

Unlike metadata inspection, this operation loads
waveform samples into memory.

### Limitations of Inspect Waveform

Header-only inspection does not verify individual
sample values or assess signal quality. It may still
require substantial disk I/O, depending on the format.

An empty input returns a DataFrame with the expected
metadata columns.

These examples assume `inventory` is configured as in the [quickstart](../getting-started/quick-start.md).

## Metadata schema

Each row represents a trace record, not necessarily a unique file.

| Column | Meaning |
| --- | --- |
| `file` | Path relative to RAW_DATA_DIR, or absolute path for external files. |
| `network`, `station`, `location`, `channel` | Full NSLC trace identity. Location may be an empty string. |
| `starttime`, `endtime` | ObsPy UTCDateTime values, first and last sample |
| `sampling_rate` | Samples per second (Hz) |
| `number_of_samples` | Trace sample count |
| `duration_time` | Last minus first sample time, in seconds |
| `encoding` | MiniSEED encoding when available; otherwise None. |

!!! warning "Current limitations"
    Inspection reads complete waveform data, not just headers. The location code is not recorded. Paths outside RAW_DATA_DIR cannot be relativized by inspect_file(). Non-MiniSEED traces may not have the required MiniSEED metadata. Empty input returns an empty DataFrame without a fixed schema.

## Full NSLC identity

!!! note "Unreleased in v0.1.0"
    Waveform and StationXML metadata now retain
    all four NSLC components.

NSLC represents Network, Station, Location and Channel.

The location code distinguishes instruments or groups
of channels within a station. An empty location code
is valid and is different from "00".

```python
metadata = inventory.inspect_files_dataframe(
    inventory.find_all_files()
)

nslc = ["network", "station", "location", "channel"]

identities = metadata[nslc].drop_duplicates()

print(identities)
```

For example, `LK.LKG01..HHZ` identifies a channel
with an empty location code.

Multiple waveform records may share the same NSLC
identity while having different recording intervals.

!!! warning "Current limitations"
    Station summaries group by full NSLC. Recording
    time bounds do not establish continuous recording
    or sample-level signal quality. Use full NSLC metadata when
    distinguishing seismic sources until those
    methods are updated.

See [DatasetInventory](../reference/dataset-inventory.md).
