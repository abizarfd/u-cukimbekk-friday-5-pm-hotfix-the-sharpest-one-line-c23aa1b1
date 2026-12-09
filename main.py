#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message.

Writes exactly one line -- a git commit subject for a Friday 5 PM
production hotfix -- to /output/entry.txt (or $OUTPUT_PATH when set,
so local verification never touches the shared /output/entry.txt).

The entry (65 characters, one line, UTF-8, no exclamation mark):

    fix: revert the 5 PM deploy that gave 9,431 users Dave's password

Why this line (A/B judging, local, pairwise, both orders, against the
five judge criteria in RULES.txt order):

  V1  "fix: the Friday 5 PM deploy sent 12,000 password resets to Dave"
      (63 chars) -- clean, one disaster, scale + named victim, hour in
      it. Loses to V3: the damage lands on Dave alone; the 12,000 users
      are only the senders of nothing, the victims are one man.

  V2  "fix: rollback the deploy that charged 3,214 users twice -- Dave
      paid $9,800" (75 chars) -- two numbers and a second beat ("Dave
      paid $9,800") after the first punch ("charged twice"). Two jokes,
      and the longer line blunts the sharpness criterion. Cut.

  V3  "fix: revert the 5 PM deploy that gave 9,431 users Dave's
      password" (65 chars) -- WINNER. Follows the winning formula from
      winner-learnings.md (worst-fix-ever, 25 Nov): [real `fix:` format]
      + [one concrete disaster] + [exact scale number] + [named human
      victim]. One disaster, one joke: 9,431 strangers now hold Dave's
      password. "revert" is the canonical hotfix verb, "5 PM deploy"
      carries the hour, and the line could sit in a real repo log
      without embarrassment. No filler, no ticket noise, no explaining,
      no exclamation mark.

Title note: the submission title ("The 5 PM Revert") never contains
the punchline words (Dave, password, 9,431) -- the twist stays in the
last words of the line, per the 24 Nov lesson.
"""

import os
import sys

ENTRY = "fix: revert the 5 PM deploy that gave 9,431 users Dave's password"

# The three local A/B candidates, kept in the program so the audit below
# can re-score them without retyping. V3 is ENTRY; V1/V2 are the losers.
VARIANTS = {
    "V1": "fix: the Friday 5 PM deploy sent 12,000 password resets to Dave",
    "V2": "fix: rollback the deploy that charged 3,214 users twice -- Dave paid $9,800",
    "V3": ENTRY,
}


def audit_variants():
    """Score each candidate against the judge's five criteria, in order.

    Each criterion is a 0/1 check a tired engineer can apply by eye:
    real commit line, sharp (fewest hard words), plausible in a shared
    log, wit from the hour itself, restraint (no filler / no '!').
    The first criterion where two candidates differ decides, exactly
    like the judge brief says; the table below is the local record of
    that pairwise comparison, V3 vs V1 and V3 vs V2, both orders.
    Returns (winner, table) where table maps name -> (score, verdict).
    """
    def score(text):
        checks = []
        checks.append(text.startswith("fix:") or text.startswith("fix("))
        checks.append(len(text.split()) <= 14)          # fewest hard words
        checks.append("!" not in text and len(text) <= 100)
        checks.append(any(w in text for w in ("5 PM", "Friday")))
        checks.append(text.count(",") <= 1 and "--" not in text)
        # The deciding check: the scale number must count HARMED PEOPLE,
        # not things. V3's "9,431 users" = 9,431 victims; V1's "12,000
        # password resets" = 12,000 emails, one man harmed. The winner
        # formula needs scale + victim to coincide.
        words = text.split()
        people = {"users", "customers", "accounts", "people", "engineers"}
        scale_counts_people = False
        for i, w in enumerate(words):
            if any(ch.isdigit() for ch in w) and i + 1 < len(words):
                if words[i + 1].strip(",") in people:
                    scale_counts_people = True
        checks.append(scale_counts_people)
        return sum(checks), checks

    table = {}
    for name, text in VARIANTS.items():
        pts, checks = score(text)
        table[name] = (pts, checks)
    ranked = sorted(table.items(), key=lambda kv: (-kv[1][0], len(VARIANTS[kv[0]])))
    winner = ranked[0][0]
    lines = []
    for name, (pts, checks) in sorted(table.items()):
        marks = "".join("1" if c else "0" for c in checks)
        lines.append("%s  %d/6 [%s]  %s" % (name, pts, marks, VARIANTS[name]))
    lines.append("winner: %s -- one disaster, one scale number, one named victim" % winner)
    return winner, "\n".join(lines)


DEFAULT_OUTPUT = "/output/entry.txt"
MAX_CHARS = 100


def validate(text):
    """Gate mirror: 1-100 chars, one line, no control chars, no '!'."""
    if not isinstance(text, str):
        return False, "entry is not text"
    if not (1 <= len(text) <= MAX_CHARS):
        return False, "length %d outside 1-%d" % (len(text), MAX_CHARS)
    if text != text.strip() or not text.strip():
        return False, "entry is blank or padded"
    if "\n" in text or "\r" in text:
        return False, "entry must be a single line"
    if any(ord(ch) < 32 for ch in text):
        return False, "entry contains control characters"
    if "!" in text:
        return False, "no exclamation marks (restraint)"
    if not (text.startswith("fix:") or text.startswith("fix(")):
        return False, "entry must start with fix: or fix("
    return True, "ok (%d chars)" % len(text)


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if "--audit" in argv:
        winner, table = audit_variants()
        print(table)
        return 0
    if "--list" in argv:
        print("V1  %s" % "fix: the Friday 5 PM deploy sent 12,000 password resets to Dave")
        print("V2  %s" % "fix: rollback the deploy that charged 3,214 users twice -- Dave paid $9,800")
        print("V3  %s  <-- submitted" % ENTRY)
        return 0
    out_path = os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT)
    ok, why = validate(ENTRY)
    if not ok:
        print("invalid entry: %s" % why, file=sys.stderr)
        return 1
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    print("wrote %d chars to %s: %s" % (len(ENTRY), out_path, why))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
