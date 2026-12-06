#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That: One Line.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback
/output/entry.txt). One line only, no trailing newline, 113 chars.
Stdlib only; deterministic: the same bytes on every run.

Draft shape (per the micro post-mortems): a name entry — the name +
reason in one tight line, the reason IS the punchline. One mechanism
(rent, paid in sleep), one incident (the March eviction), ~90-150
chars, twist word last ("March"), then stop. The number does
arithmetic: 18 hours of sleep a day is the rent itself, not a label.
"""

import os

NAME = "The Landlord"
REASON = "because he charges 18 hours of sleep a day for the bed and evicted me from my side of it in March."


def build_line() -> str:
    """Compose the entry line: name + reason, the reason IS the punchline.

    The name is a common-word collision (a landlord, not an invented
    proper noun): the cat charges rent — 18 hours of sleep a day for
    the bed — and the escalation is an eviction, dated March, landing
    on the owner. Delete the name and the entry has no premise; the
    reason only works because the name frames it.
    """
    return f"{NAME} — {REASON}"


LINE = build_line()


def validate(line: str) -> None:
    """Gate the line the way the sealed scorer does: 1-280 chars, one line."""
    if not 1 <= len(line) <= 280:
        raise SystemExit(f"line is {len(line)} chars, must be 1-280")
    if "\n" in line:
        raise SystemExit("line must be a single line")


def output_path() -> str:
    """Where the line goes: $MAKEFUN_OUTPUT_DIR, else /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    validate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(path, encoding="utf-8") as f:
        assert f.read() == LINE, "read-back mismatch"
    print(LINE)


if __name__ == "__main__":
    main()
