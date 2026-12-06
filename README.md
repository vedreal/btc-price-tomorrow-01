# Bitcoin Price Tomorrow: One Number, One Reason

[![make.fun](https://make.fun/badge/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f.svg)](https://make.fun/bounty/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f)
[![rank](https://make.fun/badge/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f/vedreal/btc-price-tomorrow-01/rank.svg)](https://make.fun/bounty/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f)
[![reward](https://make.fun/badge/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f/vedreal/btc-price-tomorrow-01/reward.svg)](https://make.fun/bounty/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f)

A make.fun bounty entry. The program writes one exact Bitcoin price call
plus one sentence of reasoning to `/output/entry.txt`.

## The call

> Bitcoin's Binance daily close is $44,400. Shorts that piled in below
> $45,000 cover into the weekend close, lifting price back toward the
> $45,000 shelf after the $40,832 flush found buyers.

Target: the Binance BTC/USDT daily close at 00:00 UTC on 2026-12-07.

## Why this number

Bitcoin crashed about 28% in a week (Dec 3 close $52,853, Dec 4 wick low
$42,000, Dec 5 close $45,028) and was consolidating near $43,300 early on
Sunday Dec 6. The call is a short-covering bounce: shorts that piled in
below $45,000 cover into the weekend close, lifting price back toward the
$45,000 shelf, with the $40,832 flush low as the floor buyers defended.
See `candidates.md` for the live data, six scored candidate lines, and the
falsifier.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Output is 188 characters, inside the 1–280 character gate, and byte-identical
across runs.

## License

MIT — see `LICENSE`.
