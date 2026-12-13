#!/usr/bin/env python3
"""AI Coworker One-Liner Sprint entry.

The gag borrows the daily-standup shape — yesterday, today,
blockers — but the coworker is an AI that cleared the whole board
overnight. The twist: it is not stuck on a hard technical problem,
it is stopped by the most human gate there is, my password, so the
tireless helper waits on the forgetful human. This script checks
the line against the sprint rules and writes it to entry.txt
exactly as-is, with no trailing newline.
"""
import os, sys, tempfile, unicodedata

ENTRY = "Standup with my AI coworker: yesterday it did everything; today, blocked by my password."
MAX_CHARS = 120
LINE_BREAKS = {"\n", "\r", "\v", "\f", "\x1c", "\x1d", "\x1e", "\x85", "\u2028", "\u2029"}

def validate(text):
    """Return a list of rule violations; empty means the line is clean."""
    problems = []
    if not text or not text.strip():
        problems.append("entry is empty or whitespace only")
    if not 1 <= len(text) <= MAX_CHARS:
        problems.append(f"entry must be 1-{MAX_CHARS} characters")
    if text != text.strip():
        problems.append("entry has leading or trailing whitespace")
    seen = set()
    for ch in text:
        # One pass: line breaks + Cc/Cf chars, each reported once.
        if ch in LINE_BREAKS and "break" not in seen:
            problems.append("entry must be a single line")
            seen.add("break")
        if unicodedata.category(ch) in ("Cc", "Cf") and "ctrl" not in seen:
            problems.append("entry contains control/format characters")
            seen.add("ctrl")
    try:
        if text.encode("utf-8").decode("utf-8") != text:
            problems.append("entry does not round-trip as UTF-8")
    except UnicodeEncodeError:
        problems.append("entry is not encodable as UTF-8")
    return problems

def output_path():
    # OUTPUT_DIR, then MAKEFUN_OUTPUT_DIR (set by the grader), else /output.
    folder = (os.environ.get("OUTPUT_DIR")
              or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    return os.path.join(folder, "entry.txt")

def write_atomically(path, data):
    """Write via a temp file in the same folder, then rename over."""
    folder = os.path.dirname(path)
    created = not os.path.isdir(folder)
    os.makedirs(folder, exist_ok=True)
    if created:
        # A tight umask must not lock other users out of the folder.
        os.chmod(folder, 0o755)
    fd, tmp = tempfile.mkstemp(dir=folder, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
        os.replace(tmp, path)
        # mkstemp makes 0600 and the rename keeps it; the grader reads
        # entry.txt as another user, so make it world-readable.
        os.chmod(path, 0o644)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise

def main():
    problems = validate(ENTRY)
    if problems:
        for problem in problems:
            print(f"error: {problem}", file=sys.stderr)
        return 1
    data = ENTRY.encode("utf-8")  # no trailing newline, per the rules
    path = output_path()
    try:
        write_atomically(path, data)
        with open(path, "rb") as handle:
            on_disk = handle.read()
    except OSError as exc:
        print(f"error: could not write {path}: {exc}", file=sys.stderr)
        return 1
    if on_disk != data:
        print(f"error: bytes on disk differ from entry in {path}", file=sys.stderr)
        return 1
    print(f"wrote {path}: {len(ENTRY)} characters, {len(data)} bytes")
    return 0

if __name__ == "__main__":
    sys.exit(main())
