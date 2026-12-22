#!/usr/bin/env python3
"""Family Tree, Curb Pickup 6:05

One line, at most 200 characters, spoken by the Christmas tree itself on
Christmas morning: its complaint after weeks of holding up ornaments,
lights and a star while everyone else slept.

The grievance is kept as a small tally of concrete facts -- how long the
tree has stood there, what it has been carrying, and the two clock times
that bookend Christmas morning -- and the line is assembled from those
parts, then self-checked before it is written out.
"""

from dataclasses import dataclass
from pathlib import Path

MAX_CHARS = 200


@dataclass(frozen=True)
class Tally:
    """What the tree has endured, in numbers it can prove."""

    since: str          # the day the decorating started
    ornaments: int      # baubles hung on its branches
    lights: int         # bulbs it has kept glowing
    star: str           # the topper, and its condition
    gifts_at: str       # when the presents were opened
    stripped_at: str    # when it was stripped for disposal
    destination: str    # where it is headed next
    nickname: str       # what the family called it, in quotes


TALLY = Tally(
    since="Dec. 1",
    ornaments=83,
    lights=612,
    star="crooked star",
    gifts_at="6:04",
    stripped_at="6:05",
    destination="the curb",
    nickname="\u201cfamily tree.\u201d",
)


def assemble(tally: Tally) -> str:
    """Build the complaint sentence by sentence from the tally."""
    service = (
        f"Since {tally.since}, I held {tally.ornaments} ornaments, "
        f"{tally.lights} lights, and your {tally.star}."
    )
    betrayal = (
        f"At {tally.gifts_at} you opened gifts; "
        f"at {tally.stripped_at} you stripped me for {tally.destination}."
    )
    verdict = f"So much for {tally.nickname}"
    return " ".join((service, betrayal, verdict))


def self_check(line: str, tally: Tally) -> None:
    """Fail loudly rather than submit a line that breaks the rules."""
    assert line.strip(), "line must not be empty"
    assert "\n" not in line and "\r" not in line, "line must be one line"
    assert len(line) <= MAX_CHARS, f"line is {len(line)} chars, limit {MAX_CHARS}"
    required = (
        tally.since,
        f"{tally.ornaments} ornaments",
        f"{tally.lights} lights",
        tally.star,
        tally.gifts_at,
        tally.stripped_at,
        tally.destination,
        "family tree",
    )
    for detail in required:
        assert detail in line, f"missing key detail: {detail!r}"


def write_entry(line: str) -> Path:
    """Write to /output/entry.txt, falling back to a local entry.txt."""
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(line, encoding="utf-8")
        return target
    except OSError:
        fallback = Path("entry.txt")
        fallback.write_text(line, encoding="utf-8")
        return fallback


def main() -> None:
    line = assemble(TALLY)
    self_check(line, TALLY)
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
