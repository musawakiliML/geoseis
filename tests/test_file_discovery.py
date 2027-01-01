import pytest

from geoseis.configs.configs import GeoSeisSettings
from geoseis.io.dataset_inventory import DatasetInventory


@pytest.fixture
def inventory(tmp_path):
    raw_dir = tmp_path / "raw"
    raw_dir.mkdir()

    nested = raw_dir / "LKG01"
    nested.mkdir()

    for name in (
        "a.miniseed",
        "b.mseed",
        "c.MSEED",
        "d.msd",
        "notes.txt",
    ):
        (nested / name).touch()

    (nested / "directory.mseed").mkdir()

    settings = GeoSeisSettings(
        PROJECT_ROOT=tmp_path,
        RAW_DATA_DIR=raw_dir,
        RAW_DIR=raw_dir,
    )

    return DatasetInventory(settings)


def test_default_discovery(inventory):
    result = inventory.find_all_files()
    print(result)

    assert [path.name for path in result] == [
        "a.miniseed",
        "b.mseed",
        "c.MSEED",
        "d.msd",
    ]

    assert all(path.is_file() for path in result)


def test_single_and_multiple_suffixes(inventory):
    single = inventory.find_all_files("MSEED")

    assert [path.name for path in single] == [
        "b.mseed",
        "c.MSEED",
    ]

    multiple = inventory.find_all_files(
        [".miniseed", ".msd"]
    )

    assert [path.name for path in multiple] == [
        "a.miniseed",
        "d.msd",
    ]


def test_custom_source(inventory, tmp_path):
    other = tmp_path / "other"
    other.mkdir()

    expected = other / "example.mseed"
    expected.touch()

    assert inventory.find_all_files(
        source_dir=other
    ) == [expected]


@pytest.mark.parametrize(
    "suffixes",
    ["", ".", [], [".mseed", ""]],
)
def test_invalid_suffixes(inventory, suffixes):
    with pytest.raises(ValueError):
        inventory.find_all_files(suffixes)


def test_missing_and_invalid_source(inventory, tmp_path):
    with pytest.raises(FileNotFoundError):
        inventory.find_all_files(
            source_dir=tmp_path / "missing"
        )

    not_a_directory = tmp_path / "file.txt"
    not_a_directory.touch()

    with pytest.raises(NotADirectoryError):
        inventory.find_all_files(
            source_dir=not_a_directory
        )