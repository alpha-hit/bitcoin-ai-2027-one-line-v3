# One Line for 2027: Bitcoin and AI

[![make.fun · u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![rank](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/alpha-hit/bitcoin-ai-2027-one-line-v3/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![reward](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/alpha-hit/bitcoin-ai-2027-one-line-v3/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)

Entry for the [make.fun bounty "One Line for 2027: Bitcoin and AI"](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0).

> "In 2027, your AI will pay another AI 0.0004 BTC over Lightning to skip a queue — then expense it as 'networking' and neither of you will ever know."

## What it does

`main.py` is a stdlib-only, deterministic Python program. It assembles the
line above from clause segments joined with single spaces, validates it
before writing anything (single line, one sentence ending with a full
stop, exact word count of 29, 147 characters under the 160 limit, no
double spaces, plus a SHA-256 pin and an ordinal-sum-mod-100000 pin of
the exact line), then writes `entry.txt` containing the line followed by
a newline.

## How to run

```sh
python3 main.py
```

This writes `entry.txt` in the current directory. To write it elsewhere,
set the output directory:

```sh
MAKEFUN_OUTPUT_DIR=/path/to/dir python3 main.py
```

The program prints the line along with its character and word counts.

## License

MIT — see [LICENSE](LICENSE).
