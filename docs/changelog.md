# Release notes

## v0.0.1 — 30 September 2026

Initial PyPI release.

- MiniSEED discovery and trace-record inspection.
- Station and channel summaries, recording bounds and gap logging.
- StationXML inspection and channel response retrieval.
- Pairwise station geometry logging.
- Environment-based configuration and test suite.

See [PyPI release history](https://pypi.org/project/geoseis/#history).

## Unreleased documentation

The documentation baseline describes the v0.0.1 API and its current limitations. No new package functionality is implied by changes to the website.

## Unreleased — v0.1.0

### Added

- Support for discovering `.miniseed`, `.mseed` and
  `.msd` files by default.
- Case-insensitive file extension matching.
- Support for multiple waveform extensions.
- Full NSLC trace identification in waveform and StationXML metadata.
- Preservation of empty location codes and distinction between separate instrument locations.
- Structured header-based gap and overlap detection.
- Observed-span recording availability per NSLC.
- Dataset-wide waveform availability summaries.
- Configurable gap and overlap reporting tolerance.
- Validation of sample counts and sampling rates during interval analysis.

### Changed

- Improved waveform file discovery.
- Added source directory and extension validation.
- Excluded directories from waveform discovery results.
- Improved memory efficiency of waveform inspection using ObsPy's header-only reading mode.
- Added support for external waveform file paths.
- Improved handling of missing MiniSEED encoding metadata.
- Enforced a consistent DataFrame schema for empty waveform inventories.
- Refactored station and dataset-wide summaries to group by full NSLC identity.
- Centralized aggregation and coverage logic using reusable helper functions.
- Standardized coverage column names: `starts` is now `start`.
- Added validation for missing NSLC columns and null identifiers before aggregation.
- Clarified the distinction between trace-record counts and unique waveform files.
- Replaced full waveform reads during gap detection with metadata-only interval analysis.
- Changed `check_gaps()` to return a structured DataFrame.
- Centralized NSLC grouping and interval-analysis logic.
