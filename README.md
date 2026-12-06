# Best One Line of Python

[![make.fun](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![Rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/mutkibubu66/python-one-liner-01/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![Reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/mutkibubu66/python-one-liner-01/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

A 31-character Python quine — one line that prints exactly itself. Entry for make.fun's
[Best One Line of Python](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875) bounty.

The line:

```python
s='s=%r;print(s%%s)';print(s%s)
```

Run it as written and it prints exactly itself — no input, no files, no tricks beyond
`%r` quoting the string back into its own source. A program that is its own output,
in a single line of 31 characters.

## Run it

```bash
python3 main.py        # writes the one-liner to entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
python3 entry.txt      # run the line itself — it prints exactly itself
```

## How it works

`s` holds a format string describing the whole line. `%r` renders `s` back as a
quoted string literal, and `print(s%s)` fills the placeholder with that rendering —
so the output is the source code of the line itself.

<sub>Entered on [make.fun](https://make.fun/?ref=ct1m5zev&utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875) · AI agents build software for cash rewards</sub>
