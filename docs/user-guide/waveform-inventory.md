# Waveform inventory

A seismic archive often contains many files and multiple trace records per file. GeoSeis provides a consistent starting point for checking what is present.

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
