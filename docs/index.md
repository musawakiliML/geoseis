# GeoSeis

**Explore seismic datasets with confidence.**

GeoSeis is a Python toolkit for exploring seismic waveforms, station metadata and recording geometry. It grew out of the Lady Knox Geyser field experiment and is intended to support reproducible analysis of geothermal and volcanic environments.

**Current release: 0.0.1** · MIT licensed · Python 3.11+

[Get started](getting-started/quick-start.md){ .md-button .md-button--primary }
[View on GitHub](https://github.com/musawakiliML/geoseis){ .md-button }

## What GeoSeis can do today

<div class="grid cards" markdown>

- **Discover waveforms**

    Recursively locate MiniSEED files and extract trace metadata.

    [Waveform inventory](user-guide/waveform-inventory.md)

- **Explore stations and channels**

    Summarize recording time bounds, sample counts and sampling rates.

    [Station summaries](user-guide/station-summaries.md)

- **Inspect instruments**

    Read StationXML, examine channel metadata and retrieve responses.

    [StationXML](user-guide/stationxml.md)

- **Explore station geometry**

    Calculate pairwise distances and azimuths from station coordinates.

    [Station geometry](user-guide/station-geometry.md)

</div>

## Install

```bash
python -m pip install geoseis==0.0.1
```

GeoSeis works alongside ObsPy and pandas; it does not replace them.

!!! note "Scope of v0.0.1"
    GeoSeis currently provides exploration and inventory tools. Signal processing, event detection, machine learning and DAS interoperability are future directions, not released features. See the [roadmap](development/roadmap.md).

## Research and development

Start with the [synthetic dataset example](examples/synthetic-dataset.md), then explore the [Lady Knox case study](examples/lady-knox.md). Contributions, tests and documentation evolve together: see [contributing](development/contributing.md).

Maintained by Musa Adamu Wakili. [PyPI](https://pypi.org/project/geoseis/) · [Source and license](https://github.com/musawakiliML/geoseis)
