from unittest.mock import Mock

import numpy as np
import pytest
from obspy import Stream, Trace, UTCDateTime, read

from geoseis.configs.configs import GeoSeisSettings
from geoseis.io import dataset_inventory as inventory_module
from geoseis.io.dataset_inventory import DatasetInventory


@pytest.fixture
def inspection(tmp_path):
    raw_dir = tmp_path / "raw"
    raw_dir.mkdir()

    settings = GeoSeisSettings(
        PROJECT_ROOT=tmp_path,
        RAW_DATA_DIR=raw_dir,
        RAW_DIR=raw_dir,
    )

    return DatasetInventory(settings)


def make_waveform(channel="HHZ", *, network="XX", location=""):
    return Trace(
        data=np.arange(100, dtype=np.int32),
        header={
            "network": network,
            "station": "TEST",
            "location":location,
            "channel": channel,
            "sampling_rate": 20.0,
            "starttime": UTCDateTime("2026-01-01"),
        },
    )


def test_header_only_inspection(inspection, monkeypatch):
    path = inspection.RAW_DATA_DIR / "one.mseed"

    make_waveform().write(str(path), format="MSEED")

    reader = Mock(wraps=read)

    monkeypatch.setattr(
        inventory_module, "read", reader
    )

    row = inspection.inspect_file(path)[0]

    reader.assert_called_once_with(
        path.resolve(), headonly=True
    )

    assert row["number_of_samples"] == 100
    assert row["sampling_rate"] == 20.0
    assert row["duration_time"] == pytest.approx(4.95)
    assert row["file"] == "one.mseed"

    header = read(path, headonly=True)[0]

    assert header.stats.npts == 100
    assert header.data.size == 0
    assert read(path)[0].data.size == 100


def test_multiple_traces(inspection):
    path = inspection.RAW_DATA_DIR / "multi.mseed"

    stream = Stream([
        make_waveform("HHZ"),
        make_waveform("HHN"),
    ])

    stream.write(str(path), format="MSEED")

    rows = inspection.inspect_files_dataframe([path])

    assert len(rows) == 2
    assert set(rows["channel"]) == {"HHZ", "HHN"}
    assert rows["number_of_samples"].sum() == 200


def test_external_path_and_missing_encoding(
    inspection, tmp_path
):
    path = tmp_path / "external.sac"

    make_waveform().write(str(path), format="SAC")

    row = inspection.inspect_file(path)[0]

    assert row["file"] == str(path.resolve())
    assert row["encoding"] is None


def test_empty_inventory_schema(inspection):
    result = inspection.inspect_files_dataframe([])

    assert result.empty

    assert list(result.columns) == [
        "file",
        "network",
        "station",
        "location",
        "channel",
        "starttime",
        "endtime",
        "sampling_rate",
        "number_of_samples",
        "duration_time",
        "encoding",
    ]

def test_full_nslc_identity(inspection):
    path = inspection.RAW_DATA_DIR / "nslc.mseed"

    stream = Stream([
        make_waveform(location=""),
        make_waveform(location="00"),
        make_waveform(location="10"),
        make_waveform(network="YY", location="00"),
    ])

    stream.write(str(path), format="MSEED")

    metadata = inspection.inspect_files_dataframe([path])

    identities = set(
        metadata[
            ["network", "station", "location", "channel"]
        ].itertuples(index=False, name=None)
    )

    assert identities == {
        ("XX", "TEST", "", "HHZ"),
        ("XX", "TEST", "00", "HHZ"),
        ("XX", "TEST", "10", "HHZ"),
        ("YY", "TEST", "00", "HHZ"),
    }

    assert len(metadata) == 4
    assert metadata["number_of_samples"].sum() == 400
    assert metadata["location"].isna().sum() == 0