# StationXML and instrument responses

StationXML describes instruments and channels, including geographic coordinates, orientation, sample rates and responses.

```python
channels = inventory.build_channels()
info = channels.get_info()
vertical = channels.get_info(channel_code="HHZ")
print(vertical)
```

## Compare waveform and StationXML identities

GeoSeis preserves full NSLC identity in both waveform
and StationXML metadata.

```python
nslc = ["network", "station", "location", "channel"]

waveforms = inventory.inspect_files_dataframe(
    inventory.find_all_files()
)

xml = channels.get_info().rename(
    columns={"channel_code": "channel"}
)

waveform_ids = waveforms[nslc].drop_duplicates()
xml_ids = xml[nslc].drop_duplicates()

comparison = waveform_ids.merge(
    xml_ids,
    on=nslc,
    how="outer",
    indicator=True,
)

print(comparison)
```

The comparison identifies sources present in both
datasets or only one dataset.

It does not validate instrument response epochs,
sample rates or calibration.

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
