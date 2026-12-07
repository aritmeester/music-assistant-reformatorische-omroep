# Release and community catalog admission (#9)

## Release strategy

The first target is v0.1.0, an alpha-stage provider with six native Icecast radio stations. The provider has no additional runtime dependencies and does not use GraphQL. It ships an original neutral provider icon; station-specific broadcaster artwork is optional and deferred until usage is established.

Catalog admission requires a published GitHub release with a normal semantic version tag (for example v0.1.0), not a draft or GitHub prerelease. The manifest's alpha stage describes maturity independently of GitHub release type. Do not publish until the pre-admission gates below are satisfied.

## Pre-admission gates

- Locked CI, lint, type checks, tests and official catalog checks pass for the exact release commit.
- Isolated development server playback and metadata checks pass (docs/ACCEPTANCE.md D01–D10).
- Record target server/channel and verified compatibility. Stable 2.11 checks are outstanding (#7); no claim of 2.10.15 installation support.
- Confirm all bundled streams are permitted for the intended listeners; clarify access expectations where necessary. No bypass of access restrictions.
- Confirm distribution considerations and any artwork use. Apache-2.0 covers this project's code, not broadcaster content.
- Update README, changelog, known limitations and support instructions.
- Maintainer reviews the official catalog rules and approves publishing.

## Publish and submit

1. Publish a GitHub release tagged v0.1.0 at the validated commit with release notes. Do not use the prerelease flag for a catalog submission.
2. The repository owner or manifest code owner completes the [submission form](https://github.com/music-assistant/community-catalog/issues/new?template=submit-provider.yml).
   - Repository: aritmeester/music-assistant-reformatorische-omroep
   - Folder: reformatorische_omroep
   - Tag prefix: empty
   - Moving from server: no
   - Required ownership and rules acknowledgements: maintainer confirms personally.
3. Review the registry's automated results and any maintainer requests. Admission is not guaranteed by green CI.
4. After admission, install from a compatible server's Marketplace and complete HAOS acceptance tests H01–H10. Do not claim production validation until those tests pass. Fix discovered issues in a subsequent version.

The production catalog installation test logically follows admission; it cannot be a prerequisite to the first admission release. Isolated playback and access checks are the pre-release gates instead. Keep #8 open until production acceptance is completed.

## Later releases

Use focused PRs, locked CI and semantic version tags. The catalog checks new releases automatically per supported channel. If a release is refused or fails, fix the problem and publish a new version; do not move a released tag.

## Support

Use this repository's GitHub Issues. Include server/provider version, station, player protocol, sanitized logs, expected/actual metadata and reproduction steps. Do not report provider-specific issues to the Music Assistant registry as ordinary support requests.

## References

- https://github.com/music-assistant/community-provider-template
- https://github.com/music-assistant/community-catalog
- https://github.com/music-assistant/community-catalog/blob/main/MAINTAINING.md
- https://github.com/music-assistant/.github/blob/main/COMMUNITY_CATALOG_RULES.md

No release, external submission or broadcaster contact has been made.
