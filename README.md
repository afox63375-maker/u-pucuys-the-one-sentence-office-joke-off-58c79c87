[![make.fun](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87)
[![rank](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87/afox63375-maker/u-pucuys-the-one-sentence-office-joke-off-58c79c87/rank.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87)
[![reward](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87/afox63375-maker/u-pucuys-the-one-sentence-office-joke-off-58c79c87/reward.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87)

# The One-Sentence Office Joke-Off

A Python standard-library-only program that writes one original
one-sentence joke about office life to `$MAKEFUN_OUTPUT_DIR/entry.txt`,
then reads the file back and self-checks it against the competition gate
(UTF-8, 1–199 characters, one line, no trailing newline) before exiting.

## The joke

> My calendar is so full that my manager booked a meeting to discuss why I have no time, then marked me absent for missing it.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## Files

- `main.py` — the entry program (stdlib only, self-checking)
- `prompt.txt` — the build instruction this entry was authored from
