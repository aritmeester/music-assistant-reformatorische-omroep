"""Exercise the provider loaded by the real Music Assistant test server."""

from __future__ import annotations

from typing import TYPE_CHECKING

import pytest
from music_assistant_models.enums import ImageType, MediaType, ProviderTier, StreamType
from music_assistant_models.errors import MediaNotFoundError, UnplayableMediaError

from music_assistant.controllers.streams.constants import (
    STREAMDETAILS_INBAND_TITLE_HANDOFF_KEY,
    STREAMDETAILS_INBAND_TITLE_KEY,
)
from music_assistant.mass import MusicAssistant
from music_assistant.models.music_provider import MusicProvider

if TYPE_CHECKING:
    from music_assistant_models.media_items import Radio

DOMAIN = "reformatorische_omroep"


async def test_provider_contract(mass: MusicAssistant) -> None:
    """Load, configure, browse, search and resolve all six stations offline."""
    assert mass.get_provider_manifest(DOMAIN).tier == ProviderTier.COMMUNITY
    step = await mass.config.setup_provider(DOMAIN)
    assert step.result is not None
    provider = mass.get_provider(step.result["instance_id"])
    assert isinstance(provider, MusicProvider)

    stations = await provider.browse(f"{provider.instance_id}://")
    assert [station.item_id for station in stations] == ["1", "2", "3", "4", "5", "6"]

    result = await provider.search("RO 2", [MediaType.RADIO])
    assert [radio.item_id for radio in result.radio] == ["2"]
    assert not (await provider.search("RO", [MediaType.TRACK])).radio
    assert len((await provider.search("RO", [MediaType.RADIO], limit=2)).radio) == 2

    ports = (8003, 8020, 8072, 8166, 8150, 8006)
    for index, port in enumerate(ports, 1):
        item_id = str(index)
        radio = await provider.get_radio(item_id)
        assert radio.name == f"RO Radio {item_id}"
        assert radio.provider == provider.instance_id
        await _assert_station_artwork(provider, radio, item_id)
        details = await provider.get_stream_details(item_id, MediaType.RADIO)
        assert details.path == f"http://ro{item_id}.reformatorischeomroep.nl:{port}/live"
        assert details.stream_type == StreamType.HTTP
        callback = details.stream_metadata_update_callback
        assert callback is not None
        assert details.data[STREAMDETAILS_INBAND_TITLE_HANDOFF_KEY]
        details.data[STREAMDETAILS_INBAND_TITLE_KEY] = "Lied - Koor 'Voorbeeld'"
        await callback(details, 0)
        assert details.stream_metadata is not None
        assert details.stream_metadata.title == "Lied"
        assert details.stream_metadata.artist == "Koor 'Voorbeeld'"
        previous = details.stream_metadata
        await callback(details, 2)
        assert details.stream_metadata is previous
        details.data[STREAMDETAILS_INBAND_TITLE_KEY] = "Nieuws"
        await callback(details, 4)
        assert details.stream_metadata.title == "Nieuws"
        assert not details.stream_metadata.artist
        assert not details.can_seek
        assert not details.allow_seek

    assert not provider.accepts_stored_image_path("../icon.svg")
    assert await provider.resolve_image("../icon.svg") is None
    assert await provider.resolve_image("artwork/ro7.svg") is None

    with pytest.raises(MediaNotFoundError):
        await provider.get_radio("unknown")
    with pytest.raises(MediaNotFoundError):
        await provider.get_stream_details("unknown", MediaType.RADIO)
    with pytest.raises(UnplayableMediaError):
        await provider.get_stream_details("1", MediaType.TRACK)


async def _assert_station_artwork(provider: MusicProvider, radio: Radio, item_id: str) -> None:
    """Verify the station artwork mapping and bundled image."""
    assert radio.metadata.images
    image = radio.metadata.images[0]
    assert image.type == ImageType.THUMB
    assert image.provider == provider.instance_id
    assert not image.remotely_accessible
    assert provider.accepts_stored_image_path(image.path)
    artwork = await provider.resolve_image(image.path)
    assert isinstance(artwork, bytes)
    assert artwork.startswith(b"<svg")
    assert f"Radio {item_id}".encode() in artwork
