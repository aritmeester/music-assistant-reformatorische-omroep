# Architecture

Status: proposed, 2026-12-07. No provider implementation has been validated yet.

## Scope
A standalone Music Assistant radio provider for Reformatorische Omroep. No Home Assistant-specific dependencies, core patches, separate database or browser automation.

## Components
- API client: asynchronous HTTP using the host session when supported; validate responses, timeouts, backoff and cancellation.
- Station catalogue: dynamic discovery with stable station IDs, official artwork and exact HLS URLs.
- Playlist cache: one shared snapshot for all stations; demand-driven refresh.
- Metadata resolver: timezone-aware selection of current entries, handling overlaps and gaps.
- Provider adapter: native radio objects, browsing/search and stream/metadata interfaces supported by the target MA version.

## Proposed defaults
Station TTL 60 minutes; playlist TTL 5 minutes while needed; HTTP timeout 15 seconds; configurable HLS metadata delay initially zero. These are engineering proposals, not broadcaster guarantees. Use single-flight refresh and bounded exponential backoff. Metadata failure must not stop audio. Do not retain expired track metadata as if current.

## Compatibility
Production reference: Music Assistant 2.10.15 on HAOS. Static inspection confirms the dynamic metadata contract in 2.10.15 and template-pinned 2.11 nightly. Develop against the template pin and preserve adapter compatibility where practical; stable release and installation compatibility are pending (#1). See [compatibility findings](COMPATIBILITY.md). Test Denon HEOS and Google Cast, including metadata propagation to HA (#8).

## Decisions and open questions
- GitHub Issues are the canonical backlog.
- Prefer native provider interfaces over separate HA integration.
- Prefix station display names with RO to disambiguate from other broadcasters; preserve upstream IDs.
- Use in-memory caching only; no extra persistent store.
- Europe/Amsterdam is a hypothesis, not a confirmed API contract.
- Latest matching start is an initial overlap heuristic, not validated behavior; avoid resurrecting interrupted tracks without evidence.
- Approved automated API access and distribution rights remain open (#2, #9).
- No challenge solving, clearance cookies or fingerprint impersonation.

See [API notes](API.md), [roadmap](ROADMAP.md) and [issues](https://github.com/aritmeester/music-assistant-reformatorische-omroep/issues).
