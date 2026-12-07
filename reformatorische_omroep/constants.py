"""Bundled station catalogue using published direct stream URLs."""

from dataclasses import dataclass
from types import MappingProxyType
from typing import Final

DOMAIN: Final = "reformatorische_omroep"


@dataclass(frozen=True, slots=True)
class Station:
    """A radio station and its published playback URL."""

    item_id: str
    name: str
    category: str
    description: str
    url: str


STATIONS: Final = MappingProxyType(
    {
        station.item_id: station
        for station in (
            Station(
                "1",
                "RO Radio 1",
                "Algemeen",
                "Muziek voor alle leeftijden en gepresenteerde programma's.",  # codespell:ignore alle
                "http://ro1.reformatorischeomroep.nl:8003/live",
            ),
            Station(
                "2",
                "RO Radio 2",
                "Psalmen",
                "Psalmen en de twaalf gezangen, onder meer in de berijming van 1773.",
                "http://ro2.reformatorischeomroep.nl:8020/live",
            ),
            Station(
                "3",
                "RO Radio 3",
                "Klassiek",
                "Licht klassieke en instrumentale muziek.",
                "http://ro3.reformatorischeomroep.nl:8072/live",
            ),
            Station(
                "4",
                "RO Radio 4",
                "Kinderen",
                "Christelijke muziek voor kinderen.",
                "http://ro4.reformatorischeomroep.nl:8166/live",
            ),
            Station(
                "5",
                "RO Radio 5",
                "Orgel",
                "Orgelmuziek.",
                "http://ro5.reformatorischeomroep.nl:8150/live",
            ),
            Station(
                "6",
                "RO Radio 6",
                "Psalms and Hymns",
                "Psalms and hymns.",
                "http://ro6.reformatorischeomroep.nl:8006/live",
            ),
        )
    }
)
