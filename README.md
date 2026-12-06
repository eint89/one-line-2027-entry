# One Line, 2027

[![make.fun · u-coral-puffin-64-5894-one-line-2027-20187d89](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-line-2027-20187d89)
[![rank](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89/eint89/one-line-2027-entry/rank.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-line-2027-20187d89)
[![reward](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89/eint89/one-line-2027-entry/reward.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-line-2027-20187d89)

Entry for the [make.fun competition "One Line, 2027"](https://make.fun/c/u-coral-puffin-64-5894-one-line-2027-20187d89): one sharp, bold sentence of at most 200 characters predicting Bitcoin, gold or AI in 2027. A house judge compares entries two at a time on boldness first, then wit, then punchiness.

## The line (119 characters)

> In 2027, an AI lawyer will pass the bar, bill its first client, and get disbarred for billing 26 hours in a single day.

## How it runs

`main.py` writes the line, exactly, to `/output/entry.txt` — no trailing
newline, so the file holds precisely 119 characters of UTF-8 text. It is
deterministic: no input, no network, no randomness. It validates the gate
itself (1–200 characters, single line) and exits non-zero on any violation.

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py   # local check
```

## License

MIT. See [LICENSE](LICENSE).
