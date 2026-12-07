#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That: One Line.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback
/output/entry.txt). One line only, no trailing newline, 107 chars.
Stdlib only; deterministic: the same bytes on every run.

Draft shape (per the micro post-mortems): a name entry — the name +
reason in one tight line, the reason IS the punchline. One mechanism
(a bailiff serving papers), one incident (the 4 a.m. face-sit), ~90-150
chars, twist word last ("case"), then stop. The name is the punchline:
"serves" and "case" die if you delete "Bailiff". The escalation is
ongoing — he has never lost a case.

v2 replaces the v1 "Landlord" line on four structural legs, not taste:
clock time (4 a.m.) beats a month (March); an ongoing undefeated
record beats a one-off eviction; the twist word ("case") is a thematic
payoff, not a date; and the name IS the punchline here, where v1's
rent joke survived deleting "Landlord". Batch-graded vs v1 in
GRADE-v2.md (gemini-3-flash-preview): C1 CLEARLY better, ranked 1st.
"""

import os

NAME = "Bailiff"
REASON = "because at 4 a.m. he serves his wake-up call by sitting on my face, and he has never lost a case."


def build_line() -> str:
    """Compose the entry line: name + reason, the reason IS the punchline.

    The name is a common-word collision (a bailiff, not an invented
    proper noun): the cat serves a wake-up call — at 4 a.m., by sitting
    on the owner's face — and the escalation is his undefeated record.
    Delete the name and the legal puns ("serves", "case") die with it.

    Skeleton checklist (graded first, GRADE-v2.md): second party — the
    owner, whose face is sat on; precise time — 4 a.m.; escalation —
    "never lost a case", a standing record, not a one-off; speaker —
    the owner telling the cat's story, as the brief asks.
    """
    return f"{NAME} — {REASON}"


LINE = build_line()


def validate(line: str) -> None:
    """Gate the line the way the sealed scorer does: 1-280 chars, one line."""
    if not 1 <= len(line) <= 280:
        raise SystemExit(f"line is {len(line)} chars, must be 1-280")
    if "\n" in line:
        raise SystemExit("line must be a single line")
    if line != line.strip():
        raise SystemExit("line has leading/trailing whitespace")
    if NAME not in line:
        raise SystemExit("line must carry the cat's name")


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
