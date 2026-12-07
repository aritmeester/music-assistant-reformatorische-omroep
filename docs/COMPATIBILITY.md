# Provider compatibility investigation

Date: 2026-12-07. Issue #1. Static source inspection only; no runtime installation or tests performed.

## Findings and decision

The native radio and dynamic metadata contract is present in installed MA 2.10.15. Radio Paradise's provider.py is byte-identical in 2.10.15 and 2.11.0.dev2026120703 (blob 412b96450a4c48c64cb25c24a0d18ae628a0e067). Keep the adapter compatible with both where practical; use the official template's pinned development build for development, not as a production upgrade. Stable 2.11.0 could not be fetched (no commit found for ref); recheck once released. Do not claim a supported minimum version until installation and playback tests pass.

| Contract | Implementation |
|---|---|
| Entry point | async setup(mass, manifest, config) returning MusicProvider subclass with supported features |
| Features | ProviderFeature.BROWSE and SEARCH |
| Config | async get_config_entries(self) returning tuple of ConfigEntry |
| Catalogue | async get_radio(prov_radio_id), browse(path), search(search_query, media_types, limit=5) |
| Streaming | async get_stream_details(item_id, media_type) returning StreamDetails; MediaType.RADIO, provider instance ID, exact HLS path, no seeking, duration zero |
| Metadata | stream_metadata_update_callback and stream_metadata_update_interval; async callback(self, stream_details, elapsed_time) mutates stream_details.stream_metadata |
| HLS | 2.10.15 audio controller recognizes StreamType.HLS and installs its default HLS metadata callback only when no provider callback exists. Use native HLS path; verify codec/format from actual stream, do not assume. |
| Metadata timing | Resolve schedule against wall clock with validated timezone and configurable playback delay; elapsed_time is stream-relative, not wall-clock time. No ICY handoff unless actual stream support is verified. |

Initial metadata should be best-effort; metadata failures must not stop playback. Callback interval is independent of upstream cache TTL. Search and browse are sufficient for catalogue discovery; MA favourites behavior must be tested, not assumed to require remote library mutation.

## Packaging and tooling

The official community-provider-template main README and pyproject were inspected. Use domain reformatorische_omroep and matching folder. Manifest type music, provides radio, stage alpha, codeowners @aritmeester, requirements [] if no extra dependencies, multi_instance false, documentation URL pointing to project README. Use strings.json and optional icons. Template uses Python >=3.14, uv, real server fixture music_assistant.testing, Ruff, mypy, codespell, pytest, and reusable catalog check-provider.yml workflow (folder and channel inputs). Adopt template configuration rather than inventing a packaging scheme. Provider is loaded from folder, not installed as a Python package.

Observed template server pin: 2.11.0.dev2026120703. Server pyproject pins music-assistant-models 1.1.205 in 2.10.15 and 1.1.259 in that nightly; both Python >=3.14 and aiohttp 3.14.4. Pin development dependencies and generate lockfile in a real development environment. The template's Sendspin dependencies must match the server pin. Re-pin stable 2.11 when available.

Community catalogue needs public open-source repository and normal GitHub release (not prerelease), then submission and registry checks/review. Template documents local dev container and server on localhost:8095. Do not install a second server on production HAOS just for development. Exact supported direct-from-GitHub installation path and availability in 2.10.15 remain unverified; do not claim compatibility based on callback alone.

## Primary sources

- [2.10.15 MusicProvider](https://github.com/music-assistant/server/blob/2.10.15/music_assistant/models/music_provider.py) blob 8490be442eb84c3fb44c4c6da5b1b93fe8e76ff7
- [2.10.15 Radio Paradise](https://github.com/music-assistant/server/blob/2.10.15/music_assistant/providers/radioparadise/provider.py)
- [Pinned nightly Radio Paradise](https://github.com/music-assistant/server/blob/2.11.0.dev2026120703/music_assistant/providers/radioparadise/provider.py)
- [2.10.15 audio controller](https://github.com/music-assistant/server/blob/2.10.15/music_assistant/controllers/streams/audio.py) blob a7b5e96f60cd9559613433a883435a4bd83c6395
- [Official template](https://github.com/music-assistant/community-provider-template) README blob c24ebbd21a2ba876f24a1e32e1b30d4977199fdb; pyproject blob caaf428983f49752aa79ea8450c326950d0b4b3d; CI blob 0cbe51d5b0d43be34290c13e1eccb31c9fc3c622
- [Community catalogue](https://github.com/music-assistant/community-catalog)
- [Manifest documentation](https://developers.music-assistant.io/providers/manifest/)

## Follow-up validation (transferred to implementation issues)

- #7: Verify stable 2.11 source and re-pin.
- #8: Verify installation path on 2.10.15 and stable 2.11 (or explicitly declare only tested version supported).
- Confirm actual model fields and callback behavior in real server smoke test, HLS playback and metadata propagation (#6–#8).
- API permission/reliability remains separate issue #2.

Issue #1 is complete: the investigation established the provider contract and packaging strategy. Stable version and installation verification have been transferred to #7 and #8. Version-independent client and resolver work can proceed.

## Subsequent architecture decision (#2)

Native Icecast/ICY is the initial-release path after user confirmation of metadata on all six streams. The HLS callback investigation above remains relevant for future enrichment or a verified fallback, but no custom GraphQL metadata callback is planned by default. Validate native ICY parsing/propagation in #6 and actual installation/playback in #8.
