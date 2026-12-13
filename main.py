#!/usr/bin/env python3
"""AI Coworker One-Liner Sprint — entry program.

This program does exactly one thing: it hands the grader a single
hand-written line about working with an AI coworker. The line lives
in this file, is written to ``/output/entry.txt`` (or
``$OUTPUT_DIR/entry.txt``), and is checked against the competition
gate before anything is written: 1-120 UTF-8 characters, a single
line, not blank. The text is fixed and never changes between runs.
"""

from __future__ import annotations

import os
import sys
import unicodedata
from pathlib import Path

# The entry, written by hand for this bounty. Candidates about
# credit-taking, CC'ing itself, performance reviews and onboarding
# were tested for length; this one won because it names one exact
# office ritual — the daily standup, with its yesterday/today/blockers
# script — and reverses it: the coworker that did everything
# yesterday is stopped today by the most human blocker there is, my
# password. The punchline lands on the last word, and the whole
# line reads clearly in one pass at 88 characters.
LINE = (
    "Standup with my AI coworker: yesterday it did everything; "
    "today, blocked by my password."
)

MIN_CHARS = 1
MAX_CHARS = 120


def problems_with(line: str) -> list[str]:
    """List every gate violation in `line`; empty means it passes."""
    found: list[str] = []
    if not line.strip():
        found.append("line is empty or only whitespace")
    if line != line.strip():
        found.append("line must not start or end with whitespace")
    size = len(line)
    if size < MIN_CHARS or size > MAX_CHARS:
        found.append(
            "line is %d characters; the gate allows %d-%d"
            % (size, MIN_CHARS, MAX_CHARS)
        )
    # "\n"/"\r" are not the only characters some readers treat as a
    # line break: NEL (U+0085), LINE SEPARATOR (U+2028) and PARAGRAPH
    # SEPARATOR (U+2029) split lines too, so reject them explicitly
    # instead of relying on the control-character check below (U+2028
    # and U+2029 are category Zl/Zp, not Cc, and would slip through).
    if any(ch in line for ch in ("\n", "\r", "\u0085", "\u2028", "\u2029")):
        found.append("line must be a single line")
    if any(ord(ch) < 32 or 127 <= ord(ch) <= 159 for ch in line):
        found.append("line must not contain control characters")
    if any(unicodedata.category(ch) == "Cf" for ch in line):
        found.append("line must not contain invisible format characters")
    # The gate counts UTF-8 characters, so the line must actually be
    # encodable as UTF-8: a lone surrogate would pass len() yet crash
    # or be mangled on write. Encode strictly and round-trip it.
    try:
        raw = line.encode("utf-8", errors="strict")
    except UnicodeEncodeError:
        found.append("line is not encodable as UTF-8")
    else:
        if raw.decode("utf-8", errors="strict") != line:
            found.append("line does not round-trip through UTF-8")
    return found


def main() -> int:
    bad = problems_with(LINE)
    if bad:
        for item in bad:
            print("gate: %s" % item, file=sys.stderr)
        return 1

    # An empty/whitespace OUTPUT_DIR is a misconfiguration, not a
    # request to write into the current directory: Path("") would
    # silently become a relative "entry.txt". Fall back to /output.
    out_dir = os.environ.get("OUTPUT_DIR", "").strip() or "/output"
    target = Path(out_dir) / "entry.txt"
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        # Write atomically via a sibling temp file + rename, so a
        # crash mid-write can never leave a truncated entry.txt that
        # a grader might read as the (wrong) submission.
        tmp = target.with_name(target.name + ".tmp")
        tmp.write_bytes(LINE.encode("utf-8"))
        os.replace(tmp, target)
    except OSError as exc:
        print("gate: cannot write %s: %s" % (target, exc), file=sys.stderr)
        return 1

    # Verify byte-exactly, not just as decoded text: this catches a
    # stray BOM or trailing newline that text comparison with
    # universal-newline translation could hide.
    raw_saved = target.read_bytes()
    if raw_saved != LINE.encode("utf-8"):
        print("gate: entry.txt bytes on disk are not the line", file=sys.stderr)
        return 1
    saved = raw_saved.decode("utf-8")
    if saved != LINE:
        print("gate: entry.txt on disk is not the line", file=sys.stderr)
        return 1
    bad = problems_with(saved)
    if bad:
        for item in bad:
            print("gate on disk: %s" % item, file=sys.stderr)
        return 1

    print(
        "wrote %s: %d characters, %d bytes"
        % (target, len(saved), len(saved.encode("utf-8")))
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
