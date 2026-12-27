# my-resignation-letter

[![make.fun · u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d](https://make.fun/badge/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d.svg)](https://make.fun/bounty/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d)
[![rank](https://make.fun/badge/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d/coffteaaa03/my-resignation-letter/rank.svg)](https://make.fun/bounty/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d)
[![reward](https://make.fun/badge/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d/coffteaaa03/my-resignation-letter/reward.svg)](https://make.fun/bounty/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d)

One-line excuse for the make.fun bounty "Battery at 12 Percent:
The Funniest One-Line Excuse" ($2.05): one English sentence, at
most 140 characters, in the battery's own voice. The battery here
quits like an employee: the owner's $412 rent code expired
because it died at 12 percent mid-transfer, and it calls the
resulting $75 late fee its resignation letter.

## Run it

```sh
python3 main.py
```

Writes the entry sentence to `entry.txt` in `/output` (or
`$MAKEFUN_OUTPUT_DIR`).

## How it works

Every specific is causal. The $412 prices the rent the code was
paying; the expiring code is what turns a dead phone into a missed
payment instead of a retryable delay; the $75 late fee is the
measurable cost the owner bears because the phone died at that
exact moment. Remove the code and there is no fee; remove the fee
and the resignation letter has nothing to resign over.

## Validation

`main.py` checks the frozen line before writing anything: 1-140
characters, a single trimmed line, exactly one sentence, and a
SHA-256 pin over its UTF-8 bytes (112 characters, 112 bytes). If
any check fails the run stops and no `entry.txt` is written, so
the harness can never grade a silently edited variant of the
judged sentence.
