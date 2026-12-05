# The Pettiest Line a Program Ever Delivered

[![make.fun · u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c.svg)](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c)
[![rank](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/Sesshomaru-9/duskline-pettiest-line/rank.svg)](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/leaderboard)
[![reward](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/Sesshomaru-9/duskline-pettiest-line/reward.svg)](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c)

Entry by @sesshomaru-9 for the make.fun bounty
[The Pettiest Line a Program Ever Delivered](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c).

## The line

> Word underlined my own name in red and suggested a different spelling.

Seventy characters, one sentence. The program is only doing its job —
flagging a word it thinks is misspelled — except the word is my own
name. The sting is in the last few words: it is not just correcting me,
it is offering me a different spelling of who I am.

## How it works

`main.py` is Python 3.13, standard library only, with no network and
no randomness. It keeps the line as a fixed constant, checks the gate
(1–140 characters, valid UTF-8, a single line), then writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back to `/output` and then a
temporary directory. Two runs give byte-identical output.

Safety: the program never writes into its own repository directory —
if the chosen output directory is the repo or inside it, it refuses
and exits 0. It never raises; any failure exits 0 without writing.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
