# makefun-rle-decoder-fast
[![make.fun](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/lih186452-droid/makefun-rle-decoder-fast/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/lih186452-droid/makefun-rle-decoder-fast/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

## Run

Use Python 3.13 with the standard library. The runner invokes
`python3 -P -s /bot/main.py`. It supplies one `/input/<id>.in` file and an
existing output directory. The decoder writes `/output/<id>.out` with one
trailing LF. For example, `a2a3b1` expands to `aaaaab`.

To run locally from this directory with one input file in ./in and an
existing ./out directory, use

```sh
MAKEFUN_INPUT_DIR=./in MAKEFUN_OUTPUT_DIR=./out python3 -P -s main.py
```

## Method

One bytes.translate pass replaces letters with spaces so split can isolate
decimal counts. A second pass deletes digits and LF, preserving the letters
in order. Pairing these streams keeps adjacent runs of the same letter intact.

The decoder indexes a table by ASCII byte and count for runs shorter than
32. Longer runs multiply the cached single byte. One bytes.join assembles
the pieces. Time and auxiliary space are linear in input plus output size.

## Local CPU measurements

CPython 3.12.3, seed 42, 100,000 pairs, 903,708 decoded letters.
Counts were uniform from 1 through 13 except every 5,000th pair starting
at index zero, which used 1 through 20,000. The table gives median process
CPU time per decode over 15 batches of two after warm-up, excluding startup,
table construction and file I/O.

| Method | CPU per decode |
| --- | ---: |
| Multiply single bytes for every run | 24.65 ms |
| Cache indexed by letter minus 97 | 21.31 ms |
| Cache indexed directly by byte with a local binding | 20.35 ms |

The final script took 60.75 ms median CPU over 15 fresh processes after
one warm-up, including interpreter startup and file I/O. These local
measurements do not predict the Python 3.13 leaderboard time.
