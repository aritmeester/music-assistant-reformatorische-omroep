"""Synthetic regression tests for RO stream titles."""

import pytest

from reformatorische_omroep.metadata import parse_stream_title


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("Lied  -  Koor", ("Lied", "Koor")),
        ("Lied - Koor", ("Lied", "Koor")),
        ("Prélude - Ensemble 'Voorbeeld'", ("Prélude", "Ensemble 'Voorbeeld'")),
        ("Lied - Deel II  -  Koor", ("Lied - Deel II", "Koor")),
        ("Lied - Koor - Live", ("Lied", "Koor - Live")),
        ("Nieuws", ("Nieuws", None)),
        ("Lied - ", ("Lied", None)),
        (" - Koor", ("- Koor", None)),
        ("", ("", None)),
        ("   ", ("", None)),
    ],
)
def test_parse_stream_title(value: str, expected: tuple[str, str | None]) -> None:
    """Preserve text and tolerate missing artist fields."""
    assert parse_stream_title(value) == expected
