#!/usr/bin/env python3
"""Write one funny excuse for forgetting a birthday.

The candidates are scored for the things a human judge rewards in a
one-liner: a concrete little scene, a turn at the end, first-person
embarrassment, and no wasted words. The winner must pass the gate:
exactly one line, between 1 and 200 characters, not blank.
"""

import os
from pathlib import Path

CANDIDATES = [
    # Perfectionism backfiring, with a second beat after the mistake.
    "I wouldn't send a basic 'happy birthday!!', so I spent six hours "
    "drafting something heartfelt, sent it to my own number, and "
    "replied 'aww, thanks' before realising it was me.",
    # A reminder that gets eaten.
    "I wrote your birthday on the egg I was about to fry so I wouldn't "
    "forget, then ate the reminder on toast and spent the day feeling "
    "vaguely guilty and full.",
    # An errand that escalates into the wrong purchase.
    "I remembered at 9am, decided a text was too cheap, went out for "
    "flowers, found a closing-down sale, and came home owning a kayak "
    "but no flowers.",
    # Remembering repeatedly is not the same as acting once.
    "I remembered your birthday in the shower, in traffic, and while "
    "holding my phone; each time I said 'in a minute' like a man who "
    "had never met me.",
    # Taking last year's instruction far too literally.
    "Last year you said 'don't make a fuss,' so this year I obeyed so "
    "completely that I treated your birthday like a legally binding "
    "restraining order.",
    # A coat pocket acting as a very slow time capsule.
    "I put your card in my coat pocket in March; today I wore the coat "
    "and found three receipts and your birthday, all of them expired.",
]

# Words that signal a pictured scene rather than a generic apology.
CONCRETE = {
    "egg", "toast", "kayak", "flowers", "shower", "traffic", "phone",
    "coat", "pocket", "receipts", "number", "hours", "9am", "march",
}
# Phrases that carry the turn the joke lands on.
TWISTS = {
    "aww, thanks", "own number", "ate the reminder", "owning a kayak",
    "never met me", "restraining order", "all of them expired",
}
GENERIC = {"sorry", "forgot", "busy", "calendar", "reminder app"}


def score(line):
    """Rank a candidate; higher is funnier, more human, more original."""
    words = line.lower().replace(",", " ").replace(";", " ").split()
    points = 0.0
    points += 3.0 * sum(word.strip("'.!") in CONCRETE for word in words)
    twist_hits = sum(twist in line.lower() for twist in TWISTS)
    points += 6.0 * twist_hits
    if twist_hits >= 2:
        points += 5.0  # a mistake plus a reaction beats a single turn
    points -= 4.0 * sum(word in line.lower() for word in GENERIC)
    if line.startswith("I "):
        points += 2.0  # owning the embarrassment reads human
    if "'" in line:
        points += 1.5  # a scrap of real speech helps it sound lived-in
    # Sweet spot: long enough for a scene and a turn, short enough to snap.
    points -= abs(len(line) - 165) / 18.0
    # A punchline should arrive late, not be spent in the setup.
    last_twist = max(
        (line.lower().rfind(twist) for twist in TWISTS), default=-1
    )
    if last_twist > len(line) * 0.55:
        points += 2.0
    return points


def valid(line):
    """Mirror the gate: one line, 1-200 characters, not only whitespace."""
    return (
        isinstance(line, str)
        and 1 <= len(line) <= 200
        and bool(line.strip())
        and "\n" not in line
        and "\r" not in line
    )


def choose(candidates=CANDIDATES):
    pool = [line for line in candidates if valid(line)]
    if not pool:
        raise ValueError("no candidate passes the one-line gate")
    return max(pool, key=score)


def main():
    line = choose()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
