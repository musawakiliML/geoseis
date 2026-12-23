# StationXML and instrument responses

StationXML describes instruments and channels, including geographic coordinates, orientation, sample rates and responses.

```python
channels = inventory.build_channels()
info = channels.get_info()
vertical = channels.get_info(channel_code="HHZ")
print(vertical)
```

## Inspect a particular station

```python
station_xml = inventory.inspect_stationXML(
    folder_path=inventory.RAW_DIR,
    all=False,
    station_name="LKG01",
)
response = channels.get_info(
    source_inventory=station_xml,
    channel_code="HHZ",
    response=True,
)
```

Replace LKG01 with your station code. In this mode, GeoSeis matches a dot-separated component of the XML filename stem (for example LK.LKG01.xml). Missing and ambiguous filenames raise errors.

## Interpretation

The response is an ObsPy response object for the first matching channel. It does not perform instrument-response correction, choose an epoch by timestamp, or guarantee a valid response. Inspect the matching inventory and identify the exact network, station, location, channel and epoch in ObsPy before using a response for scientific processing.

See [ChannelData](../reference/channel-data.md).
