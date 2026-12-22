#!/usr/bin/env python3
"""Family Tree, Curbside 6:05

One line, at most 200 characters, spoken by the Christmas tree itself on
Christmas morning. The complaint is modelled as a dated timeline: a long
service period carrying the decorations, then two minutes on Christmas
morning that undo it. Each timeline beat renders one clause, the beats
are joined in chronological order, and the result is validated against
the tally before anything is written out.
"""

from dataclasses import dataclass
from pathlib import Path

MAX_CHARS = 200
CLOSING = "Merry Christmas to me."


@dataclass(frozen=True)
class Burden:
    """What the tree carried, and for how long."""

    ornaments: int
    lights: int
    star: str
    duration: str

    def __post_init__(self) -> None:
        if self.ornaments <= 0 or self.lights <= 0:
            raise ValueError("ornaments and lights must be positive")
        if not self.star.strip() or not self.duration.strip():
            raise ValueError("star and duration must not be empty")

    def clause(self) -> str:
        items = (
            f"{self.ornaments} ornaments",
            f"{self.lights} lights",
            f"your {self.star}",
        )
        carried = ", ".join(items[:-1]) + f", and {items[-1]}"
        return f"I held {carried} {self.duration}."

    def evidence(self) -> tuple[str, ...]:
        return (
            f"{self.ornaments} ornaments",
            f"{self.lights} lights",
            self.star,
            self.duration,
        )


@dataclass(frozen=True)
class Morning:
    """The two Christmas-morning minutes, in order."""

    gifts_at: str
    abandoned_at: str
    destination: str

    def __post_init__(self) -> None:
        def minutes(value: str) -> int:
            hours, sep, mins = value.partition(":")
            if not sep or not hours.isdigit() or not mins.isdigit():
                raise ValueError(f"invalid time: {value!r}")
            return int(hours) * 60 + int(mins)

        if minutes(self.abandoned_at) <= minutes(self.gifts_at):
            raise ValueError("abandonment must follow gift opening")
        if not self.destination.strip():
            raise ValueError("destination must not be empty")

    def clause(self) -> str:
        beats = (
            f"At {self.gifts_at} you opened gifts",
            f"at {self.abandoned_at}, you left me {self.destination}",
        )
        return "; ".join(beats) + "."

    def evidence(self) -> tuple[str, ...]:
        return (self.gifts_at, self.abandoned_at, self.destination)


@dataclass(frozen=True)
class Complaint:
    burden: Burden
    morning: Morning
    closing: str = CLOSING

    def render(self) -> str:
        beats = (self.burden.clause(), self.morning.clause(), self.closing)
        return " ".join(beats)

    def required_details(self) -> tuple[str, ...]:
        return (
            *self.burden.evidence(),
            *self.morning.evidence(),
            self.closing,
        )


COMPLAINT = Complaint(
    burden=Burden(ornaments=83, lights=612, star="crooked star", duration="all month"),
    morning=Morning(gifts_at="6:04", abandoned_at="6:05", destination="curbside"),
)


def check_shape(line: str) -> None:
    """The entry must be a single, non-empty line within the limit."""
    if not line.strip():
        raise ValueError("line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, limit {MAX_CHARS}")


def check_evidence(line: str, complaint: Complaint) -> None:
    """Every fact in the tally must survive into the rendered line."""
    missing = [d for d in complaint.required_details() if d not in line]
    if missing:
        raise ValueError(f"missing key details: {missing!r}")


def validated_line(complaint: Complaint) -> str:
    line = complaint.render()
    check_shape(line)
    check_evidence(line, complaint)
    return line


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
    line = validated_line(COMPLAINT)
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
