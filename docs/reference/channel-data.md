# ChannelData

`geoseis.io.dataset_inventory.ChannelData(inventory)`

A dataclass wrapping one or more ObsPy inventories, normally created through DatasetInventory.build_channels().

## get_info

Signature: `get_info(source_inventory=None, channel_code=None, response=False)`

| Parameter | Behavior |
| --- | --- |
| source_inventory | Optional ObsPy Inventory or list/tuple; defaults to the wrapped inventory. |
| channel_code | Exact channel code filter such as HHZ; None includes all channels. |
| response | If true, return the first matching channel response instead of a metadata table. |

Default output: pandas DataFrame with network, station, location, channel_code, sample_rate (Hz), latitude and longitude (degrees), elevation and depth (metres), azimuth and dip (degrees).

!!! note "Location Column"
    The location column can also preserves empty location codes for stations without one.

For response=True, the first matching channel's response is returned (which may be None). If no channel matches, an empty DataFrame is returned. This behavior is not an unambiguous response lookup by full channel identity and epoch.

See the [StationXML guide](../user-guide/stationxml.md).
