# Native ICY metadata

## Findings (#6)

Static inspection of MA 2.10.15 (controllers/streams/audio.py) and the pinned
2.11 nightly (controllers/streams/radio.py) shows both extract StreamTitle
with a regex ending at the apostrophe-semicolon terminator, decode UTF-8
with ISO-8859-1 fallback, and unescape HTML. Their default spaced-hyphen
fallback assumes artist first. The observed RO1 payload instead has title
first and a double-space hyphen separator.

Both versions support provider ownership of metadata through the native
in-band title handoff, as used by Radio Paradise. The provider opts in
using STREAMDETAILS_INBAND_TITLE_HANDOFF_KEY and reads the cleaned title
from STREAMDETAILS_INBAND_TITLE_KEY in its native metadata callback. No
additional network connection, GraphQL request, or audio processing is
introduced. Callback interval: two seconds. Unchanged metadata objects
are retained; title-only announcements clear the previous artist.

## Limitations

The upstream cleaner collapses multiple spaces, so the exact original
separator may be lost. The first spaced hyphen is a heuristic when no
double-space delimiter remains. Titles containing spaced hyphens can
therefore be ambiguous; verify station-specific formats before claiming
universal accuracy. A missing or empty in-band title does not clear
metadata, since the upstream reader ignores empty titles. The callback
does not invent a new track or perform artwork lookup.

Native metadata handoff is a server-internal provider contract, verified
statically in both referenced versions, not a guarantee of future API
stability. Nightly also queues in-band titles relative to playback.
Tests cover synthetic strings and callback transitions; actual live
timing, all six formats, and HA media_title/media_artist propagation
remain acceptance tests in #8. No production deployment.

Sources:
- https://github.com/music-assistant/server/blob/2.10.15/music_assistant/controllers/streams/audio.py
- https://github.com/music-assistant/server/blob/2.11.0.dev2026120703/music_assistant/controllers/streams/radio.py
- https://github.com/music-assistant/server/blob/2.11.0.dev2026120703/music_assistant/helpers/util.py
- https://github.com/music-assistant/server/blob/2.11.0.dev2026120703/music_assistant/providers/radioparadise/provider.py
