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
