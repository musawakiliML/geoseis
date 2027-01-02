import pandas as pd
import pytest
from obspy import UTCDateTime

from geoseis.io.coverage import AVAILABILITY_COLUMNS, EVENT_COLUMNS, analyze_intervals

BASE = UTCDateTime("2026-01-01")


def record(
    start,
    npts=100,
    rate=10.0,
    **identity,
):
    return {
        "network": "XX",
        "station": "TEST",
        "location": "",
        "channel": "HHZ",
        "starttime": BASE + start,
        "sampling_rate": rate,
        "number_of_samples": npts,
        **identity,
    }


def test_gap_overlap_and_availability():

    metadata = pd.DataFrame(
        [
            record(20),
            record(0),
            record(8),
        ]
    )

    events, availability = analyze_intervals(metadata)

    assert events["kind"].tolist() == ["overlap", "gap"]

    assert events["duration_s"].tolist() == [2, 2]

    assert events.iloc[1]["start"] == pd.Timestamp("2026-01-01T00:00:18Z")

    assert events.iloc[1]["end"] == pd.Timestamp("2026-01-01T00:00:20Z")

    row = availability.iloc[0]

    assert row["span_s"] == 30
    assert row["covered_s"] == 28
    assert row["gap_s"] == 2
    assert row["overlap_s"] == 2

    assert row["availability_pct"] == pytest.approx(100 * 28 / 30)

    assert row["gap_count"] == 1
    assert row["overlap_count"] == 1


def test_adjacent_mixed_rates_and_single_sample():

    metadata = pd.DataFrame(
        [
            record(0),
            record(10, 200, 20),
            record(20, 1, 10),
        ]
    )

    events, availability = analyze_intervals(metadata)

    assert events.empty

    assert availability.iloc[0]["covered_s"] == (pytest.approx(20.1))

    assert availability.iloc[0]["availability_pct"] == 100


def test_nested_and_duplicate_records():

    metadata = pd.DataFrame(
        [
            record(0),
            record(0),
            record(2, 20),
            record(10),
        ]
    )

    events, availability = analyze_intervals(metadata)

    assert events["kind"].tolist() == [
        "overlap",
        "overlap",
    ]

    assert events["duration_s"].tolist() == [10, 2]

    row = availability.iloc[0]

    assert row["gap_s"] == 0
    assert row["covered_s"] == 20
    assert row["overlap_s"] == 12
    assert row["availability_pct"] == 100


def test_full_nslc_separation():

    metadata = pd.DataFrame(
        [
            record(0),
            record(100, location="00"),
            record(200, network="YY"),
            record(300, channel="HHN"),
        ]
    )

    events, availability = analyze_intervals(metadata)

    assert events.empty
    assert len(availability) == 4

    assert (availability["availability_pct"] == 100).all()


def test_empty_and_zero_sample_records():

    metadata = pd.DataFrame(
        [
            record(0, npts=0),
        ]
    )

    for frame in (metadata, metadata.iloc[:0]):

        events, availability = analyze_intervals(frame)

        assert events.empty
        assert availability.empty

        assert events.columns.tolist() == EVENT_COLUMNS

        assert availability.columns.tolist() == AVAILABILITY_COLUMNS


@pytest.mark.parametrize(
    "field,value",
    [
        ("sampling_rate", 0),
        ("sampling_rate", float("nan")),
        ("number_of_samples", -1),
        ("number_of_samples", 1.5),
        ("starttime", pd.Timestamp("2026-01-01")),
        ("location", None),
    ],
)
def test_invalid_headers(field, value):

    metadata = pd.DataFrame(
        [
            record(0, **{field: value}),
        ]
    )

    with pytest.raises(ValueError):
        analyze_intervals(metadata)
