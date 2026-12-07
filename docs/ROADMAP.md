# Roadmap

The [GitHub Issues](https://github.com/aritmeester/music-assistant-reformatorische-omroep/issues) are the authoritative backlog. This document describes release gates, not a duplicate task checklist.

## v0.1.0 — initial functional provider (proposed)
Prerequisites: #1, #2. Implementation: #3–#7. Validation: #8. Release: #9.
Target native radio catalogue, HLS playback, dynamic title/artist, resilient caching, tests and installation instructions. Native metadata interfaces verified in 2.10.15 and the template-pinned nightly; minimum runtime version remains provisional until installation and playback tests. See [compatibility findings](COMPATIBILITY.md).

## Later
Community distribution and HA automation migration (#9, #10). Consider expanded programme metadata only when a reliable API contract supports it.

## Definition of done
- Relevant issue acceptance criteria met and evidence recorded.
- Tests and lint pass; actual installation and playback verified for integration changes.
- Documentation and changelog updated where applicable.
- No secrets or personal infrastructure details committed.
- Known limitations recorded, no untested compatibility claims.
- Release only after supported API access and distribution considerations are resolved.

## Priority convention
P0: prerequisite/blocker. P1: initial implementation and validation. P2: release/follow-up. Track status through issue state, link commits/PRs to issues, close only when verified.
