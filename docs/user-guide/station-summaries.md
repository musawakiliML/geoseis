# Station summaries and gaps

```python
stations = inventory.build_stations()
for (network, code), station in stations.items():
    print(network, code)
    print(station.get_size())
    print(station.get_aggregate())
    print(station.get_coverage())
```

`build_stations()` returns one `StationData` per (network, station). Aggregates report trace-record counts, time extremes, distinct sample rates and summed samples by station and channel.

## Coverage versus availability

A time span is not a measurement of actual availability. A trace starting at 00:00 and another ending at 01:00 may have a gap between them. Overlaps can also inflate sample totals.

```python
for station in stations.values():
    station.check_gaps()
```

In v0.0.1, this reads the files associated with each channel, invokes ObsPy's gap/overlap detection and logs the number of returned entries. It returns `None`; the logged number is not a gap duration. Multi-channel or multi-station files may include extra traces because the loaded stream is not explicitly filtered.

!!! warning "Identity and scale"
    Summaries group by station and channel, not complete NSLC identity. All-station summaries can conflate station codes across networks. The files count represents trace records. Gap checks can be memory intensive.

See the [StationData reference](../reference/station-data.md).
