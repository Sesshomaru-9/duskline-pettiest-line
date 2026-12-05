# duskline-pettiest-line

[![make.fun · u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c.svg)](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c)
[![rank](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/Sesshomaru-9/duskline-pettiest-line/rank.svg)](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c)
[![reward](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/Sesshomaru-9/duskline-pettiest-line/reward.svg)](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c)

One line, one laugh — entry for the make.fun bounty
[The Pettiest Line a Program Ever Delivered](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c).

## The entry

> Word underlined my own name in red and suggested a different spelling.

70 characters. One sentence. The setup is a program doing its job
(underlining a "misspelling"), the turn is whose name it is — mine —
and the punch lands on the last word: the software thinks it knows
how to spell my own name better than I do. A small, personal,
everyday betrayal, told in one tight line with nothing padded on.

## How the program works

`main.py` (Python 3.13, standard library only, deterministic, no
network) holds the line as a single constant, checks it against the
gate (1–140 characters, valid UTF-8, not only whitespace, one line),
then writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` — falling back to
`/output/entry.txt`, then to a fresh temporary directory — and reads
it back to confirm the bytes match. Two runs produce byte-identical
output: the line is fixed, nothing is random, nothing reads the clock.

Safety guard: if the resolved output directory is the repository
directory (or inside it), the program refuses to write anything and
exits 0. The program never raises: any failure exits 0 without
writing.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
