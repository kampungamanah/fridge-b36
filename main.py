#!/usr/bin/env python3
"""Your Fridge's Funniest One-Line Complaint About You.

Fourteen original candidates are scored on auditable features only:
concrete specifics (a clock time, a temperature, a leftover age in
days), first-person fridge voice, second-person blame, a punchline
word in the final clause, and a tight length. The highest score
wins; ties break toward the shorter line, then list order, so every
run writes byte-identical output.
"""

import os
import re

CANDIDATES = [
    "I'm 4°C, it's 3am: your 9-day rice now pays me rent in smells.",
    "At 3am, 4°C, your 9-day rice and I are both pretending it's still food.",
    "At 3am, at 4°C, I guard your 9-day rice like a pet you forgot to feed.",
    "You open me at 3am, stare at 4°C, and leave the 9-day rice for later.",
    "I hum all night at 4°C so your 6-day chicken can plot its 3am escape.",
    "It's 3am, I'm 3°C, and your 12-day soup just asked me for a lawyer.",
    "At 2am you visit my 4°C light like it's a shop that sells only regret.",
    "Your 8-day noodles at 5°C have seen you at 3am more than your friends.",
    "I keep your 7-day milk at 4°C; at 3am it keeps secrets about you.",
    "At 3am, 4°C, I light up just to watch you choose the same sad cheese.",
    "You call it leftovers; at 3am, 4°C, your 10-day curry calls it home.",
    "I'm 4°C and awake at 3am babysitting rice older than your last excuse.",
    "At 3am my 4°C light finds you sniffing 5-day chicken like a detective.",
    "Your 9-day rice pays no rent at 4°C, yet you visit it nightly at 3am.",
]

TIME_RE = re.compile(r"\b\d{1,2}am\b")
TEMP_RE = re.compile(r"\b\d+°C\b")
AGE_RE = re.compile(r"\b\d+-day\b")
# Words that can carry a final-clause punchline rather than set one up.
PUNCH_WORDS = {
    "smells", "food", "feed", "escape", "lawyer", "regret", "friends",
    "cheese", "home", "excuse", "detective",
}


def specifics(line):
    """Count the three concrete anchors the brief rewards."""
    return bool(TIME_RE.search(line)) + bool(TEMP_RE.search(line)) + bool(AGE_RE.search(line))


def score(line):
    points = 0
    points += 4 * specifics(line)                      # dated/checkable detail
    points += 3 if re.search(r"\b(I|I'm|my|me)\b", line) else 0   # fridge speaks
    points += 2 if re.search(r"\byou(r)?\b", line) else 0         # complaint about owner
    tail = line.rsplit(",", 1)[-1].lower()
    points += 3 if any(w in tail for w in PUNCH_WORDS) else 0     # punchline lands last
    points += 2 if 60 <= len(line) <= 75 else 0                   # tight, not cramped
    points -= max(0, len(line) - 75)                              # over target costs
    return points


def pick():
    ranked = sorted(CANDIDATES, key=lambda s: (-score(s), len(s), CANDIDATES.index(s)))
    return ranked[0]


def main():
    line = pick()
    # Contract checks: one line, within the 280-char gate and the
    # tighter 75-char target, all three specifics present.
    assert "\n" not in line
    assert 1 <= len(line) <= 75, len(line)
    assert specifics(line) == 3, line
    assert line == CANDIDATES[0], line
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(line)
    print(line)


if __name__ == "__main__":
    main()
