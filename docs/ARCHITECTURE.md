# Architecture

Status: proposed implementation, revised 2026-12-07 following the successful native ICY metadata investigation (#2). No custom provider has been tested yet.

## Scope
Standalone Music Assistant radio provider for Reformatorische Omroep. Initial release uses native Icecast playback and ICY metadata, with a bundled six-station catalogue. No GraphQL runtime dependency, separate database, Home Assistant-specific dependency, core patch or browser automation.

## Components
- Bundled catalogue: stable IDs, RO-prefixed names, descriptions, categories, published direct stream URLs, permitted artwork or neutral fallback.
- Provider adapter: native Radio objects, browse, search and StreamDetails using the verified upstream contract.
- Music Assistant native streaming pipeline: consumes Icecast audio and in-band ICY metadata. Verify title/artist interpretation and HA propagation (#6, #8); the provider now uses a native in-band handoff callback to correct the demonstrated title-first ordering issue (see METADATA.md).

## Decisions
- No API polling, playlist cache, timezone resolver or HLS metadata delay calculations for v0.1.0.
- Prefer HTTPS if verified; document HTTP transport limitations otherwise. Do not invent HTTPS URLs. HLS fallback only if independently verified and necessary.
- Playback must not depend on metadata or artwork availability.
- Preserve upstream station IDs as strings. Catalogue updates ship with provider releases.
- GitHub Issues are the canonical backlog.
- GraphQL dynamic catalogue, richer programme data, schedule-based metadata and their prior caching designs are deferred to #3/#4. See [API observations](API.md); establish supported access before implementing. Never circumvent challenges or authentication.

## Compatibility
Production reference: Music Assistant 2.10.15 on HAOS. User verified RO1 native metadata in MA and all six direct streams expose metadata. Static provider interface investigation completed in #1; development uses the official template pin, preserving compatibility where practical. Actual provider installation, stable version verification, codec/transport checks, HEOS/Cast testing and separate HA title/artist propagation remain #6–#8. See [compatibility findings](COMPATIBILITY.md).

## Release gates
Validate all six stations in the provider, native metadata behavior, supported installation procedure, live channel access expectations, artwork use and distribution permissions (#5–#9). No claims of independent live stream validation beyond user-reported tests.

See [roadmap](ROADMAP.md) and [issues](https://github.com/aritmeester/music-assistant-reformatorische-omroep/issues).
