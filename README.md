# AI Coworker One-Liner Sprint

[![AI Coworker One-Liner Sprint](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604.svg)](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604)
[![Rank](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604/tranquilnaturevista-code/ai-coworker-one-liner/rank.svg)](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604)
[![Reward](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604/tranquilnaturevista-code/ai-coworker-one-liner/reward.svg)](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604)

Entry for the [make.fun bounty "AI Coworker One-Liner Sprint"](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604) ($2.05, 4 paid places, free to enter).

## What it does

`main.py` writes one original line to `/output/entry.txt`:

> Standup with my AI coworker: yesterday it did everything; today, blocked by my password.

The line names one exact office ritual — the daily standup, with its
yesterday / today / blockers script — instead of a generic AI joke.
The coworker that did everything yesterday is stopped today by the
most human blocker there is: my password. The punchline lands on the
last word, and the whole line reads clearly in one pass.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

Deterministic: the same line on every run. The output is 88
characters of UTF-8 text, within the 1–120 character gate, on a
single line.
