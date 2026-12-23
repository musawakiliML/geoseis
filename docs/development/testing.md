# Testing

From the repository root:

```bash
poetry install --with dev
poetry run pytest
```

The existing tests use synthetic ObsPy traces and inventories, pandas frames, temporary paths and mocks. The suite covers discovery, metadata extraction, summaries, geometry calls and StationXML selection.

## Testing a new method

- Check typical inputs, empty inputs and invalid arguments.
- Prefer deterministic synthetic signals with known expected outcomes.
- Add integration tests with small real-format files written to temporary locations.
- Test multi-network/multi-location data, time bounds and unit correctness where applicable.
- Verify that examples and API return values remain consistent with implementation.

Do not commit large or restricted research datasets. A small generated fixture should be the default.

A documentation build checks site structure and links; it does not prove scientific correctness or execute every code example. Run example scripts and the package test suite separately.

The Tests GitHub Actions workflow runs the locked Poetry test environment on Python 3.11 for pull requests and pushes to dev and main.
