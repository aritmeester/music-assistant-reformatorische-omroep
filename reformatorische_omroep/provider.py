"""Native radio catalogue and stream details."""

from __future__ import annotations

import asyncio
from pathlib import Path
from typing import TYPE_CHECKING

from music_assistant_models.enums import ContentType, ImageType, MediaType, StreamType
from music_assistant_models.errors import MediaNotFoundError, UnplayableMediaError
from music_assistant_models.media_items import (
    AudioFormat,
    MediaItemImage,
    ProviderMapping,
    Radio,
    SearchResults,
)
from music_assistant_models.streamdetails import StreamDetails, StreamMetadata

from music_assistant.controllers.streams.constants import (
    STREAMDETAILS_INBAND_TITLE_HANDOFF_KEY,
    STREAMDETAILS_INBAND_TITLE_KEY,
)
from music_assistant.models.music_provider import MusicProvider

from .constants import STATIONS, Station
from .metadata import parse_stream_title

if TYPE_CHECKING:
    from music_assistant_models.config_entries import ConfigEntry


class ReformatorischeOmroepProvider(MusicProvider):
    """Expose the broadcaster's radio stations through native MA interfaces."""

    @property
    def is_streaming_provider(self) -> bool:
        """Return whether this is a streaming provider."""
        return True

    async def get_config_entries(self) -> tuple[ConfigEntry, ...]:
        """Return the configuration entries; no credentials are needed."""
        return ()

    @staticmethod
    def _station(item_id: str) -> Station:
        """Return a known station or raise the native media error."""
        try:
            return STATIONS[item_id]
        except KeyError as err:
            raise MediaNotFoundError(f"Unknown RO station: {item_id}") from err

    def _radio(self, station: Station) -> Radio:
        """Build a native radio object with a stable provider mapping."""
        radio = Radio(
            item_id=station.item_id,
            provider=self.instance_id,
            name=station.name,
            provider_mappings={
                ProviderMapping(
                    item_id=station.item_id,
                    provider_domain=self.domain,
                    provider_instance=self.instance_id,
                    available=True,
                )
            },
        )
        radio.metadata.description = station.description
        radio.metadata.description_language = "en" if station.item_id == "6" else "nl"
        radio.metadata.add_image(
            MediaItemImage(
                provider=self.instance_id,
                type=ImageType.THUMB,
                path=f"artwork/ro{station.item_id}.svg",
                remotely_accessible=False,
            )
        )
        return radio

    def accepts_stored_image_path(self, path: str) -> bool:
        """Accept only the six bundled artwork identifiers."""
        return path in {f"artwork/ro{item_id}.svg" for item_id in STATIONS}

    async def resolve_image(self, path: str) -> bytes | None:
        """Resolve bundled artwork without accepting arbitrary filesystem paths."""
        if not self.accepts_stored_image_path(path):
            return None
        image_path = Path(__file__).parent / path
        return await asyncio.to_thread(image_path.read_bytes)

    async def get_radio(self, prov_radio_id: str) -> Radio:
        """Return a radio station by provider ID."""
        return self._radio(self._station(prov_radio_id))

    async def browse(self, path: str) -> list[Radio]:
        """Return the flat station catalogue."""
        return [self._radio(station) for station in STATIONS.values()]

    async def search(
        self, search_query: str, media_types: list[MediaType], limit: int = 5
    ) -> SearchResults:
        """Search radio names, categories and descriptions locally."""
        results = SearchResults()
        query = search_query.casefold().strip()
        if MediaType.RADIO not in media_types or not query or limit <= 0:
            return results

        matches = [
            self._radio(station)
            for station in STATIONS.values()
            if query
            in (
                f"Reformatorische Omroep {station.name} RO {station.item_id} "
                f"{station.category} {station.description}"
            ).casefold()
        ]
        results.radio = matches[:limit]
        return results

    async def get_stream_details(self, item_id: str, media_type: MediaType) -> StreamDetails:
        """Return a direct live stream for the native radio resolver."""
        if media_type != MediaType.RADIO:
            raise UnplayableMediaError(f"Unsupported media type: {media_type}")
        station = self._station(item_id)

        # RO1's format was verified. Leave other formats to MA's probing.
        audio_format = (
            AudioFormat(content_type=ContentType.MP3, bit_rate=192)
            if station.item_id == "1"
            else AudioFormat()
        )
        # MA detects ICY from the response headers and manages in-band metadata.
        return StreamDetails(
            provider=self.instance_id,
            item_id=station.item_id,
            audio_format=audio_format,
            media_type=MediaType.RADIO,
            stream_type=StreamType.HTTP,
            path=station.url,
            duration=0,
            allow_seek=False,
            can_seek=False,
            stream_metadata_update_callback=self._update_stream_metadata,
            stream_metadata_update_interval=2,
            data={STREAMDETAILS_INBAND_TITLE_HANDOFF_KEY: True},
        )

    async def _update_stream_metadata(
        self, stream_details: StreamDetails, elapsed_time: int
    ) -> None:
        """Convert the native in-band title into RO title-first metadata."""
        data = stream_details.data
        if not isinstance(data, dict):
            return
        raw_title = data.get(STREAMDETAILS_INBAND_TITLE_KEY)
        if not isinstance(raw_title, str):
            return
        title, artist = parse_stream_title(raw_title)
        if not title:
            return

        current = stream_details.stream_metadata
        if current and current.title == title and current.artist == artist:
            return
        stream_details.stream_metadata = StreamMetadata(title=title, artist=artist)
