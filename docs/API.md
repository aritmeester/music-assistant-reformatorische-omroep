# API observations

Observed 2026-12-07 from user-supplied Android APK endpoint strings and successful terminal responses. This is an empirical contract, not official API documentation.

Endpoint: https://beheer.reformatorischeomroep.nl/graphql

GET query parameter, URL encoded:
```graphql
query stations @cache {
  stations {
    id title text content
    active_image(w: 400, dpr: 2)
    image_mobile(w: 400, dpr: 2)
    stream_url_app __typename
  }
}
```

```graphql
{
  playlists {
    id
    playlist { id title author date length start end __typename }
    __typename
  }
}
```

## Observed schema
Stations: integer id, title, nullable text and content, active_image object (observed URL/id/name/title), image_mobile array, stream_url_app. Six IDs 1–6 matched playlist IDs in the observed snapshot. Station response included cache status hit. HLS paths are case-sensitive; use supplied URLs, not constructed paths.

Playlist entries: integer id, title, author (may be empty), date YYYY-MM-DD, length MM:SS, start/end YYYY-MM-DD HH:MM:SS without offset. Entries include past and future times, overlaps and non-strict ordering. Example: a music entry spanning 21:00:55–21:10:32 overlapped news at 21:01:03–21:03:03 and another music entry at 21:03:54–21:08:33. Do not assume array order or non-overlapping intervals. Confirm timezone and actual playback behavior (#4).

## Access
Initial curl request returned HTTP 403 with cf-mitigated: challenge. Subsequent requests returned JSON HTTP 200 after changing client request headers. Causality, permitted automated use, rate limits and long-term reliability have not been established. No credentials were used in those successful tests. Obtain supported access; treat future challenges as errors and back off (#2).

## Fixtures
Use minimal synthetic or appropriately sanitized representative samples; avoid committing complete broadcast schedules, private tokens, cookies, device identifiers or APK binaries. Validate missing and malformed fields, partial GraphQL errors and unknown station IDs.

## Publicly documented playback alternative (issue #2)

The broadcaster's [FAQ](https://reformatorischeomroep.nl/faq), inspected 2026-12-07, explicitly lists third-party internet radio links for all six channels:

| Station | Published HTTPS playlist |
|---|---|
| 1 | https://radio1.reformatorischeomroep.nl/live.m3u |
| 2 | https://radio2.reformatorischeomroep.nl/live.m3u |
| 3 | https://radio3.reformatorischeomroep.nl/live.m3u |
| 4 | https://radio4.reformatorischeomroep.nl/live.m3u |
| 5 | https://radio5.reformatorischeomroep.nl/live.m3u |
| 6 | https://radio6.reformatorischeomroep.nl/live.m3u |

These are M3U playlist URLs, not necessarily HLS. Resolve and test the actual stream and inspect whether standard ICY now-playing metadata is available. Prefer native ICY metadata if it contains accurate title/artist, and use the published stream links as a playback fallback independent of GraphQL. Actual stream contents, reachability, codec and metadata are untested. The FAQ separately mentions passwords for channels 2–6 on the website; confirm access expectations and do not bypass authentication. Scope remains live radio, not on-demand subscriber content.

No public GraphQL developer documentation, rate limit or permission for third-party automated access was located in the search. Successful HTTP 200 is not confirmation of supported use. Contact info@ro.nl (listed in FAQ) to ask for supported metadata access, client identification, polling limits, artwork use, and clarification of live channel access. No message sent yet.

Proposed client behavior for approved API access: identify the provider honestly; honor Retry-After, stop repeated requests on challenges/403, use bounded backoff on transient failures, share cached results, avoid idle playlist polling. Initial station TTL 60 minutes and active playlist TTL 5 minutes are proposals only. Never log cookies or authorization headers. Do not retry a challenge with alternate identities. Keep playback independent of metadata access. No automatic fallback to an undocumented metadata endpoint.

Historical investigation: issue #2 sought supported API access or an adequate public metadata alternative. See final decision below.

## Live stream probe (2026-12-07)

User tested all six published HTTPS M3U URLs: each returned HTTP 403 (response headers not captured; cause unconfirmed). Direct RO1 stream `http://ro1.reformatorischeomroep.nl:8003/live` returned HTTP 200 without credentials, Icecast 2.4.0-kh15, audio/mpeg, 192 kbps, stereo, 44100 Hz, icy-pub:1 and icy-metaint:16000 when requesting Icy-MetaData: 1. The five-second timeout was expected for continuous audio. This confirms interleaved metadata framing, not the contents or accuracy of StreamTitle. Next: capture a bounded sample and inspect metadata; compare with actual playback and GraphQL schedule. Other direct station endpoints and HTTPS support remain unverified. Prefer encrypted transport when available.

### Native metadata payload confirmed

RO1 captured StreamTitle contains actual title and artist, matching an earlier GraphQL playlist entry. Observed delimiter is two spaces, hyphen, two spaces; artist contains embedded apostrophes and title contains accented characters. Preserve apostrophes and Unicode; do not assume delimiter or encoding universal from one sample. Prefer native Icecast metadata for now-playing if all stations and MA propagation validate. GraphQL enrichment/catalogue remains optional and subject to supported access. Do not infer exact live timing from a short buffered capture. Test other stations and encrypted transport before release.

### Music Assistant playback confirmation

User confirms the direct RO1 Icecast URL provides track information in the installed Music Assistant 2.10.15 environment. Native ICY is therefore the preferred now-playing mechanism for RO1. Separate title/artist attributes in Home Assistant, other stations, transport security and long-term stability have not yet been verified. GraphQL enrichment is no longer a prerequisite for RO1 current-track display.


## Final source decision (2026-12-07)

User confirms all six direct Icecast streams expose metadata after testing the following published URLs. RO1 also displays track information in Music Assistant 2.10.15. Raw logs for stations 2–6 were not provided; their codec, bitrate, precise payload formatting and HTTPS support remain unverified.

| Station | Direct stream |
|---|---|
| 1 | http://ro1.reformatorischeomroep.nl:8003/live |
| 2 | http://ro2.reformatorischeomroep.nl:8020/live |
| 3 | http://ro3.reformatorischeomroep.nl:8072/live |
| 4 | http://ro4.reformatorischeomroep.nl:8166/live |
| 5 | http://ro5.reformatorischeomroep.nl:8150/live |
| 6 | http://ro6.reformatorischeomroep.nl:8006/live |

Source: [broadcaster FAQ](https://reformatorischeomroep.nl/faq) and user-reported tests.

Decision: use bundled catalogue and native Icecast/ICY for v0.1.0. No GraphQL runtime dependency. Earlier API investigation and cache proposals above are retained for optional future enrichment (#3/#4), not current architecture. Supported GraphQL access is unresolved and must be established before implementing that enhancement. No broadcaster contact sent. Remaining native playback, metadata propagation and transport verification belong to #5–#8; distribution/artwork/access considerations to #9. Issue #2 investigation completed.
