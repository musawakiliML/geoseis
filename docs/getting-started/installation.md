# Installation

## Published package

Use Python 3.11 or newer within the package's declared Python 3 version range. A virtual environment is recommended.

```bash
python -m venv .venv
source .venv/bin/activate  # macOS/Linux
python -m pip install geoseis==0.0.1
python -c "from geoseis.io.dataset_inventory import DatasetInventory; print('GeoSeis imported')"
```

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1`.

## Source checkout

```bash
git clone https://github.com/musawakiliML/geoseis.git
cd geoseis
poetry install --with dev
poetry run pytest
```

The runtime dependencies include ObsPy, pandas, Matplotlib and pydantic-settings. Pytest and Twine live in the development dependency group.

For website development, follow the separate [documentation workflow](../development/documentation.md). Continue to [configuration](configuration.md).
