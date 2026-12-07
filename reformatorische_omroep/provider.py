"""Native radio catalogue and stream details."""

from __future__ import annotations

from typing import TYPE_CHECKING

from music_assistant_models.enums import ContentType, MediaType, StreamType
from music_assistant_models.errors import MediaNotFoundError, UnplayableMediaError
from music_assistant_models.media_items import AudioFormat, ProviderMapping, Radio, SearchResults
from music_assistant_models.streamdetails import StreamDetails

from music_assistant.models.music_provider import MusicProvider

from .constants import STATIONS, Station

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
        return radio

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
        )
