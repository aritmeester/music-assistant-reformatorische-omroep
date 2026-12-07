"""Parse the title-first format used by Reformatorische Omroep."""


def parse_stream_title(value: str) -> tuple[str, str | None]:
    """Split title and artist, preserving punctuation and title-only announcements."""
    # MA cleans the raw ICY title before handing it to the provider, so multiple
    # spaces may already have been collapsed. Prefer the original delimiter
    # when present; otherwise the first spaced hyphen is our best heuristic.
    separator = "  -  " if "  -  " in value else " - "
    title, found, artist = value.partition(separator)
    if not found:
        return value.strip(), None
    if not title.strip():
        return value.strip(), None
    return title.strip(), artist.strip() or None
