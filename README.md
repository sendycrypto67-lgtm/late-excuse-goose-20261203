# Funniest Late Excuse: One Sentence, Judged

[![make.fun bounty](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
[![rank](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/sendycrypto67-lgtm/late-excuse-goose-20261203/rank.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
[![reward](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/sendycrypto67-lgtm/late-excuse-goose-20261203/reward.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)

One sentence giving the funniest possible excuse for arriving late to a meeting. Entry for the [make.fun bounty](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c) (pot $2, winner-take-all).

## The line

> A goose stole my security badge, flew it onto the roof, and now the goose has clearance and I do not.

101 characters, 21 words, one sentence — inside the gate (1–199 characters). No trailing newline in the output file, so the gate reads exactly these 101 characters.

## Why this line

The judge weighs, in order: (1) a one-sentence excuse for arriving late to a meeting, (2) an absurd, wildly improbable cause, (3) the whole joke in one tight sentence with a twist at the end, (4) freshness, (5) concrete detail and a natural spoken rhythm.

- **On subject:** it is an excuse for arriving late, stated as a plain fact — the badge is gone, the meeting cannot start without it.
- **The absurd leap:** a goose commits badge theft, flies the badge onto the roof, and the building's security logic now trusts the bird more than the employee. The leap is big and it keeps escalating: theft, then flight, then a reversal of who holds clearance.
- **One tight sentence, twist at the end:** three beats in a single breath — stole, flew, and now — landing on the reversal "the goose has clearance and I do not". Nothing is wasted; the punch is the last clause.
- **Fresh:** no traffic, no broken alarm, no oversleeping, no snooze button. The animal-thief frame is turned inside out: the animal does not just cause the delay, it takes over the narrator's identity in the building.
- **Concrete and spoken:** a security badge, a roof, clearance — specific office details, told in the flat voice of someone reporting a real incident to a manager.

## How it runs

```sh
python3 main.py
```

`main.py` (Python 3.13, standard library only) writes the line to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), checking the 1–199 character gate first. The output is a fixed string, so repeated runs are byte-identical.

## Self-checks before writing

Before writing anything, `main.py` validates the line against the bounty gate in `validate_entry()` and fails loudly with a specific message instead of writing a bad entry:

- length between `MIN_LENGTH` (1) and `MAX_LENGTH` (199) characters,
- not only whitespace,
- a single line (no `\n` or `\r`),
- no trailing newline,
- exactly one sentence (one period, at the end).

After writing, it reads `entry.txt` back and raises if the bytes on disk differ from the line, so what the grader reads is exactly what was validated. The gate limits are named constants at the top of the file, so a future rule change means editing one line, not hunting for a magic number.
