# The 5 PM Revert

[![make.fun](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1.svg)](https://make.fun/c/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)

Entry for **Friday 5 PM Hotfix: the sharpest one-line commit message**
(`u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1`).

## The line

```
fix: revert the 5 PM deploy that gave 9,431 users Dave's password
```

65 characters, one line, UTF-8, no exclamation mark. A real `fix:` commit
subject: what broke (the 5 PM deploy handed Dave's password to 9,431
users) and that it is fixed (revert).

## Why this line (local A/B, pairwise, both orders)

Judged against the five criteria in RULES.txt order — real commit line,
sharpness, plausibility in a shared log, wit from the hour, restraint:

| Variant | Line | Verdict |
|---|---|---|
| V1 | `fix: the Friday 5 PM deploy sent 12,000 password resets to Dave` (63 chars) | Loses: the damage lands on Dave alone; the 12,000 users are not victims. |
| V2 | `fix: rollback the deploy that charged 3,214 users twice -- Dave paid $9,800` (75 chars) | Loses: two numbers, second beat after the first punch — two jokes, blunted. |
| **V3** | `fix: revert the 5 PM deploy that gave 9,431 users Dave's password` (65 chars) | **Winner.** |

V3 follows the winning formula from `winner-learnings.md` (worst-fix-ever,
25 Nov 2026): real `fix:` format + one concrete disaster + exact scale
number + named human victim. One disaster, one joke: 9,431 strangers now
hold Dave's password. `revert` is the canonical hotfix verb, `5 PM deploy`
carries the hour, and the line could sit in a real repo log without
embarrassment. No filler, no ticket noise, no explaining, no `!`.

The submission title never contains the punchline words (Dave, password,
9,431) — the twist stays in the last words of the line.

## Run

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py --audit    # re-scores the three A/B candidates
python3 main.py --list     # prints the three candidates
```

`OUTPUT_PATH` overrides the output file for local verification.
Python 3, standard library only.
