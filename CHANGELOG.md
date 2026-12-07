# Changelog

All notable changes will be documented here.

## [Unreleased]

### Added
- Initial development backlog and project design documentation.

- Version-specific provider contract investigation and compatibility findings (#1).

- Initial native radio provider: six bundled stations, search, browse and HTTP stream resolution with native ICY detection (#5). Runtime validation pending.

### Changed
- Adopt native Icecast/ICY and a bundled catalogue for the first release after user confirmation of metadata on all six stations (#2).
- Defer GraphQL enrichment and schedule-based resolver (#3, #4).

- Provider-scoped title-first ICY metadata correction and regression tests (#6).
- Locked development dependencies and passing nightly CI (#7).
- Installation, acceptance and catalog admission documentation (#8, #9).

No catalog release exists yet; production validation remains pending.
