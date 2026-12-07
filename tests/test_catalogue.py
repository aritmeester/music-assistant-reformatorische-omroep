"""Offline checks for the bundled radio catalogue."""

from reformatorische_omroep.constants import STATIONS


def test_catalogue_contains_six_stations() -> None:
    """Station IDs must remain stable."""
    assert tuple(STATIONS) == ("1", "2", "3", "4", "5", "6")


def test_catalogue_has_unique_streams() -> None:
    """Each station has its own published direct endpoint."""
    assert len({station.url for station in STATIONS.values()}) == len(STATIONS)
    for item_id, station in STATIONS.items():
        assert station.item_id == item_id
        assert station.url.startswith(f"http://ro{item_id}.reformatorischeomroep.nl:")
        assert station.url.endswith("/live")
        assert station.name == f"RO Radio {item_id}"
