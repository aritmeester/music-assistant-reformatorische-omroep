# Reformatorische Omroep for Music Assistant

Music Assistant provider for Reformatorische Omroep with live radio streaming and dynamic track metadata.

**Status: initial implementation merged; automated nightly validation passed. No catalog release is available yet.**

The project aims to provide a bundled catalogue of the broadcaster's six radio stations, station artwork where permitted, native Icecast playback and live ICY metadata through native Music Assistant interfaces.

## Project resources

- [Development backlog](https://github.com/aritmeester/music-assistant-reformatorische-omroep/issues)
- [Roadmap and release gates](docs/ROADMAP.md)
- [Architecture and decisions](docs/ARCHITECTURE.md)
- [Version-specific provider contract](docs/COMPATIBILITY.md)
- [Observed API contract](docs/API.md)
- [Installation and development testing](docs/INSTALLATION.md)
- [Acceptance tests](docs/ACCEPTANCE.md)
- [Metadata interpretation](docs/METADATA.md)
- [Release and catalog admission](docs/RELEASE.md)
- [Contributing](CONTRIBUTING.md)
- [Changelog](CHANGELOG.md)

## Compatibility and support

Static source inspection confirms the native radio metadata callback in 2.10.15 and the template-pinned 2.11 nightly. Development targets the official template pin; stable 2.11 and installation compatibility remain unverified. No supported runtime version is claimed yet.

This is an independent community project, not an official broadcaster integration. The initial release requires no GraphQL API access. All six direct streams have user-confirmed native metadata; provider installation, title/artist propagation, transport security, artwork and distribution permissions remain to be verified before release.

See the backlog for current implementation status.
