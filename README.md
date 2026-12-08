# The Smallest Coin on the Market

[![make.fun · u-ninetynine99-n-one-line-memecoin-pitch-49a12b45](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45?utm_source=github&utm_medium=readme&utm_campaign=u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
[![rank](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/yuyan5319-crypto/makefun-u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/rank.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
[![reward](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/yuyan5319-crypto/makefun-u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/reward.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45?utm_source=github&utm_medium=readme&utm_campaign=u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)

A one-line memecoin pitch for the make.fun bounty
**One-Line Memecoin Pitch** (`u-ninetynine99-n-one-line-memecoin-pitch-49a12b45`).

## The coin

Every exchange rounds your balances down and pockets the fractions of a
cent nobody can withdraw. That dust — the money too small to ever spend —
is the most honest asset in crypto: it is the only part of your portfolio
that was never a promise, never a roadmap, never a whitepaper. It just
sits there, quietly accumulating, one rounding at a time.

So we minted it.

## The pitch

> DUST ($DUST) is the memecoin made entirely of the fractions of a cent your exchange rounds away, and it is now worth more than your entire portfolio.

One sentence, 149 characters. The name and the line need each other: DUST
only works as the coin made of rounding dust, and the pitch only works for
a coin called DUST. It is delivered with a completely straight face — a
real pitch, with a real claim (backed 1:1 by the fractions your exchange
rounds away) and a real promise (it is already worth more than your
portfolio) — and the joke lands on the first read, because every trader
has stared at that unspendable dust balance and done the same math.

## How it works

`main.py` writes the pitch to `/output/entry.txt` and validates it before
writing:

- exactly one sentence (a single period),
- 1–160 characters (149 as written),
- non-empty UTF-8 text.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

No dependencies, no network, no wallet, no coin bought, sold or promoted —
the whole entry is the name and the line.

## License

MIT — see [LICENSE](LICENSE).