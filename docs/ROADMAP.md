# Roadmap

The [GitHub Issues](https://github.com/aritmeester/music-assistant-reformatorische-omroep/issues) are the authoritative backlog. This document describes release gates, not a duplicate task checklist.

## v0.1.0 — initial functional provider (proposed)
Prerequisites: #1, #2. Implementation: #5–#7. Validation: #8. Release: #9.
Target bundled six-station catalogue, native Icecast playback, ICY title/artist information, tests and installation instructions. No GraphQL dependency or schedule-based metadata resolver. Native metadata interfaces verified in 2.10.15 and the template-pinned nightly; minimum runtime version remains provisional until installation and playback tests. See [compatibility findings](COMPATIBILITY.md).

## Later
Community distribution and HA automation migration (#9, #10). Optional GraphQL catalogue/programme enrichment (#3) and schedule resolver (#4) are deferred (P3). Pursue only if a supported API contract and demonstrated need exist.

## Definition of done
- Relevant issue acceptance criteria met and evidence recorded.
- Tests and lint pass; actual installation and playback verified for integration changes.
- Documentation and changelog updated where applicable.
- No secrets or personal infrastructure details committed.
- Known limitations recorded, no untested compatibility claims.
- Release only after applicable live stream access, artwork and distribution considerations are resolved. Supported GraphQL access is a gate for optional API enrichment only.

## Priority convention
P0: prerequisite/blocker. P1: initial implementation and validation. P2: release/follow-up. P3: optional deferred enhancement. Track status through issue state, link commits/PRs to issues, close only when verified.

## Admission and production testing order

Complete isolated development playback, compatibility checks and distribution/access review before publishing the first catalog release. Admission requires a published release. Production catalog installation and HAOS acceptance therefore follow admission (#8), not precede it. See [installation](INSTALLATION.md), [acceptance plan](ACCEPTANCE.md) and [release gates](RELEASE.md).
