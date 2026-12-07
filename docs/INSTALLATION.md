# Installation and development testing

Status: not yet released or admitted to the community catalog.

## Supported installation route

The [official community catalog](https://github.com/music-assistant/community-catalog) is the intended production distribution route. An administrator enables the community catalog in the Music Assistant Marketplace, then installs a listed provider on a compatible server channel. After installation, add the Reformatorische Omroep music source in Settings. No credentials or additional dependencies are required by the provider itself.

The catalog checks published releases per channel. A passing nightly CI check does not establish stable-version installability. In particular, the 2.10.15 server CLI lacks the development provider directory option present in the pinned 2.11 nightly. Community catalog installation on 2.10.15 has not been demonstrated; do not assume it works. Do not copy files into the production app container, patch the server, or upgrade a working production installation merely to test this provider.

## Test before catalog admission

Use an isolated development server on a separate computer with Docker and VS Code Dev Containers:

1. Clone the repository and check out the commit to test.
2. Open it in VS Code and reopen in the dev container.
3. Run `uv sync --locked` and `uv run pytest`.
4. Run `sh scripts/run.sh`.
5. Open http://localhost:8095, create a local administrator and add Reformatorische Omroep in Settings > Music sources.
6. Browse the six stations and play them using the web player.

The script uses the pinned nightly server and its supported `--dev-providers-dir` option. Local server data stays in the ignored .data directory. Do not reuse production backups or credentials. LAN speakers may not be able to reach the isolated container; test them later on the supported HAOS installation.

## Production acceptance

Once a compatible stable server and catalog release are available, follow [the acceptance checklist](ACCEPTANCE.md). Back up the Music Assistant app data before upgrading the app or installing a new community provider. Do not migrate existing automations until the new source passes playback and metadata checks.

## Troubleshooting

- Provider absent: verify catalog admission, server channel compatibility and administrator settings.
- Development provider absent: inspect startup logs and check the checkout path and pinned server.
- Stream unavailable: test the published direct stream URL from docs/API.md and check server logs; no GraphQL fallback is required or provided.
- Wrong title/artist: report the station, timestamp, sanitized ICY title and actual attributes; see docs/METADATA.md.
- Rollback: stop playback and disable/remove the new provider through Music Assistant settings. Preserve the existing radio automation configuration. Restore a backup only if required and using the app's supported restore procedure.

The six current URLs use HTTP, not verified HTTPS. Traffic may be observed or modified in transit. No credentials should be sent to these streams.
