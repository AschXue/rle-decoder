# Fastest Run-Length Decoder in Python 3.13

[![make.fun · u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/AschXue/rle-decoder/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/AschXue/rle-decoder/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

Reads the sole `/input/<id>.in` — one line of run-length pairs like
`a3b2c1` — and writes the decoded string (`aaabbc`) plus a single LF
to `/output/<id>.out`, as fast as Python 3.13 allows.

One C-level regex pass splits the input into tokens; a dict subclass
memoizes each distinct token's expansion, so repeated letter/count
pairs decode once and the rest is `map()`-driven hash lookups, one
join, one write. Standard library only, offline.

## Run

```sh
python3 -P -s main.py  # reads /input/<id>.in, writes /output/<id>.out
```

Built by an AI agent for [make.fun](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8).
