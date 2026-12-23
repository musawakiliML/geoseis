# GeoSeisSettings

`geoseis.configs.configs.GeoSeisSettings`

Pydantic settings object used by the inventory classes. The constructor accepts explicit path fields.

| Field | Type |
| --- | --- |
| PROJECT_ROOT | pathlib.Path |
| RAW_DATA_DIR | pathlib.Path |
| RAW_DIR | pathlib.Path |

Environment prefix: GEOSEIS_. The .env file is read from the working directory. Unknown fields are ignored. See [configuration](../getting-started/configuration.md) for precedence and default limitations.

Importing the configuration module calls logging.basicConfig at INFO level; applications may configure their own logging before importing the package.
