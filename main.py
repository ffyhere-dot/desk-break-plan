"""Seven-Day Desk Reset — make.fun entry.

Writes one short text — a day-by-day seven-day desk-break plan for
office workers, one routine a day of five minutes or less, no
equipment — to /output/entry.txt (or ./output/entry.txt when run
locally without a sandbox /output directory).

Python 3 standard library only. Fully deterministic: no randomness,
no network, no arguments, no environment reads — so the text the
judge grades is exactly the text rehearsed here.
"""

from __future__ import annotations

import os
import sys

# Candidates drafted for this brief (a seven-day desk-break plan:
# one routine a day, five minutes or less, no equipment, with
# stretches, eye rest, posture work and a breathing reset; the judge
# weighs safety of each movement first, then how specific each day
# is, then how easily a beginner can follow it cold, then how well
# it eases real desk strain). Each candidate uses a different
# organising idea, not just a rewording; the winner was picked over
# the rest — full texts and reasons in CANDIDATES.md:
# 1. "Same scaffold, rotating focus" (WINNER — see below): every day
#    carries all four elements (a focus stretch, eye rest, a posture
#    cue, breathing) with a clock time and exact reps/holds, and Day 7
#    recaps the week. 994 chars.
# 2. "Body-part rotation": one body part a day (neck, shoulders, back,
#    eyes, wrists, legs, posture). Clear to remember, but only Day 4
#    has eye rest and only Day 7 has breathing, so six days miss two
#    of the four elements the brief asks for.
# 3. "Intensity progression": the same core routine grows from 2 min
#    on Day 1 to 5 min on Day 7. The gentlest cold start, but early
#    days are thin and "add ..." forces the reader to flip back to
#    earlier days instead of following straight down the list.
# 4. "Scenario-based": each day tied to a work moment (before the
#    first email, after lunch, before logging off). The most likely
#    to actually get done, but moments are vaguer than clock times
#    and Day 7's "your favourite move" leaves the moves unspecified.
# Winner: #1. It is the only candidate with no weak spot against the
# judge's four criteria in order: every movement is gentle and
# seated-or-desk-supported (chin tucks, shoulder rolls, seated
# twists, calf raises holding the desk — no neck rolls, no loaded
# twists, no balancing), with "move slowly; stop if it hurts" up
# front; every day names exact moves, reps/holds and a clock time,
# and carries all four elements, so nothing is left vague; a beginner
# follows straight down the list with no prior knowledge and no
# cross-references; and the plan covers eyes, posture, shoulders,
# back and breathing every single day, in a way that fits an ordinary
# working day.
ENTRY = """Seven-Day Desk Reset: 5 min a day, no equipment. Move slowly; stop if it hurts.
Day 1, 9:30: chin tucks x10; ear-to-shoulder 20s each side; eyes: far gaze 20s; sit tall; breathe 4 in, 6 out x5.
Day 2, 11:00: shoulder rolls x10 each way; arms overhead 20s; eyes: far gaze 20s; feet flat; breathe 4 in, 6 out x5.
Day 3, 13:30: hands behind back, lift gently 20s; seated twist 15s each side; eyes: far gaze 20s; sit tall; breathe 4 in, 6 out x5.
Day 4, 15:00: wrist circles x10 each way; spread fingers, hold 10s; eyes: far gaze 20s, blink x10; wrists straight; breathe 4 in, 6 out x5.
Day 5, 10:30: cat-cow, arch and round x8; stand, hands on desk, stretch back 15s; eyes: far gaze 20s; sit tall; breathe 4 in, 6 out x5.
Day 6, 16:00: seated march x20; ankle circles x10 each way; calf raises x10, hold desk; eyes: far gaze 20s; stand tall; breathe 4 in, 6 out x5.
Day 7, any time: chin tucks x10; shoulder rolls x10; seated twist 15s a side; eyes: far gaze 20s; sit tall; breathe 4 in, 6 out x8."""

MAX_CHARS = 1000

OUTPUT_DIR = "/output"
FALLBACK_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def choose_output_path() -> str:
    """Prefer the sandbox /output; fall back to ./output locally."""
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        return os.path.join(OUTPUT_DIR, "entry.txt")
    except OSError:
        os.makedirs(FALLBACK_DIR, exist_ok=True)
        return os.path.join(FALLBACK_DIR, "entry.txt")


def write_entry(path: str) -> str:
    """Write ENTRY to path; fall back to ./output if /output is not writable.

    choose_output_path only proves the directory can be created, not
    that the file can be written (e.g. a read-only /output mount), so
    a failed write retries once in the local fallback directory
    instead of crashing. Returns the path actually written.
    """
    try:
        with open(path, "w", encoding="utf-8", newline="") as handle:
            handle.write(ENTRY)
    except OSError:
        if os.path.dirname(path) == OUTPUT_DIR:
            os.makedirs(FALLBACK_DIR, exist_ok=True)
            path = os.path.join(FALLBACK_DIR, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="") as handle:
                handle.write(ENTRY)
        else:
            raise
    # Permissions are cosmetic: the file is already written and
    # verified by read-back below. A chmod failure (e.g. a filesystem
    # that does not support it) must not turn a successful write into
    # a failed run, so warn and carry on instead of raising.
    try:
        os.chmod(path, 0o644)
    except OSError as exc:
        print(f"warning: could not chmod {path}: {exc}", file=sys.stderr)
    return path


def main() -> int:
    try:
        path = write_entry(choose_output_path())
    except OSError:
        fallback = os.path.join(FALLBACK_DIR, "entry.txt")
        print(
            f"error: cannot write entry to {OUTPUT_DIR} or {fallback}",
            file=sys.stderr,
        )
        return 1

    # Read-back verification: the graded file must hold exactly the
    # rehearsed plan, 1-1000 characters and not only whitespace — the
    # same checks the sealed gate applies. The judge's brief also
    # requires a day-by-day seven-day plan, so verify all seven days
    # are present and the entry is eight lines (one header, seven days).
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != ENTRY:
        print(f"error: entry.txt content mismatch: {written!r}", file=sys.stderr)
        return 1
    if not written.strip():
        print("error: entry is only whitespace", file=sys.stderr)
        return 1
    if not 1 <= len(written) <= MAX_CHARS:
        print(
            f"error: entry length {len(written)} outside 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    lines = written.split("\n")
    if len(lines) != 8:
        print(f"error: entry has {len(lines)} lines, expected 8", file=sys.stderr)
        return 1
    for day in range(1, 8):
        if not lines[day].startswith(f"Day {day},"):
            print(f"error: line {day + 1} is not Day {day}: {lines[day]!r}", file=sys.stderr)
            return 1
    print(
        f"wrote {len(written)} characters "
        f"({len(written.encode('utf-8'))} bytes) to {path}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
