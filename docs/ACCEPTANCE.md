# Acceptance test plan (#8)

Run on an isolated development server first, then on a supported Music Assistant installation with Home Assistant. Record date, provider commit or release, server version, player protocol and result. Do not publish private hostnames, tokens or full broadcast schedules.

## Development server

| ID | Test | Expected |
|---|---|---|
| D01 | Run locked CI and provider load tests | All pass |
| D02 | Add provider | No credentials, startup errors or extra requirements |
| D03 | Browse catalogue | Six stations, IDs 1–6, correct names |
| D04 | Search names, RO aliases and genres | Expected results |
| D05 | Play each station with web player | Audible live stream, correct station |
| D06 | Observe track transitions | Title/artist updates without restarting audio |
| D07 | Observe punctuation, accented characters and title-only announcements | Text preserved; prior artist cleared for title-only announcements |
| D08 | Observe titles with spaced hyphens | Record ambiguities; no claim of perfect separation |
| D09 | Add to favourites, restart server | Favourite still resolves |
| D10 | Observe idle provider and playback logs | No GraphQL requests or independent metadata polling |

## HAOS and real players

| ID | Test | Expected |
|---|---|---|
| H01 | Install from supported catalog channel | Provider loads without container modifications |
| H02 | Play all six stations | Audio and metadata work |
| H03 | Play via HEOS and Google Cast | Stable audio and correct player selection |
| H04 | Inspect HA media player state attributes | media_title and media_artist separately correct where integration exposes them |
| H05 | Track transition | Compare timestamp and actual heard audio; note buffering delay |
| H06 | Two simultaneous station streams | Independent metadata and audio |
| H07 | Stop/restart and network interruption | Native recovery or clear error, no runaway retries |
| H08 | Monitor idle and active resources | No unexpected load or persistent storage growth |
| H09 | Confirm stream transport and format | Record actual codec, bitrate and verified HTTPS availability; disclose HTTP if no supported HTTPS |
| H10 | Remove or disable provider | Existing radio automations remain usable |

Use Home Assistant Developer Tools > States to inspect the actual Music Assistant media_player entities. Compare with the Music Assistant UI and audible programme. Do not assume a particular entity ID. Record missing attributes as failures or limitations, not as successful checks.

## Release gate

Before public release, confirm access expectations for all six channels with the broadcaster if unclear. Publicly reachable streams do not alone establish listening entitlement. Do not bypass login, subscription or regional restrictions. Use no broadcaster artwork unless its use is established; the current neutral provider icon is sufficient for development.

Automated tests previously passed on the pinned nightly, but these manual tests have not been performed. Issue #8 owns the evidence and results.
