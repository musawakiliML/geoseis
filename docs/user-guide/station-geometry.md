# Station geometry

GeoSeis accepts a station-coordinate CSV from the configured metadata directory. Use unique station names and decimal-degree coordinates.

```csv
Station,Latitude,Longitude
S01,-38.3508,176.3768
S02,-38.3510,176.3770
S03,-38.3507,176.3771
```

These are illustrative coordinates, not a survey dataset.

```python
locations = inventory.inspect_stations("stations.csv")
inventory.inspect_station_geometry(locations)
```

For each unique station pair, the method logs geodetic distance (metres), forward azimuth (degrees) and back azimuth (degrees). It returns `None` in v0.0.1.

Use a standard zero-based DataFrame index and the exact capitalized column names above. Elevation, duplicate-name validation, and a returned geometry table are not implemented.

See [DatasetInventory](../reference/dataset-inventory.md).
