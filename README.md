# Bitcoin Closing Price on 7 December

[![Bitcoin Closing Price on 7 December](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2?utm_source=github&utm_medium=readme&utm_campaign=bounty)
[![Rank](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/arsalive-dot/bitcoin-closing-price-7-december/rank.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=bounty)
[![Reward](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/arsalive-dot/bitcoin-closing-price-7-december/reward.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=bounty)

Entry for the [Bitcoin Closing Price on 7 December](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2) bounty on [make.fun](https://make.fun).

## The call

> Bitcoin closes 7 December at $44,618 as buyers defend the $41,679 flash-crash low and Friday's $44,600 recovery high turns into the week's pivot after $3.6 billion of liquidations cleared leveraged longs.

One exact price for the Binance BTC/USDT daily close on 7 December 2026, plus one sentence of concrete reasoning: the $41,679 flash-crash low (4–5 December), Friday's $44,600 recovery high, and the $3.6 billion liquidation flush that cleared leveraged longs.

## How it works

`main.py` (stdlib only) writes the entry text to `/output/entry.txt` via a
temporary file plus `os.replace`, then sets mode 644. It validates the entry
first: 1–240 characters and exactly one price call.

```sh
python3 main.py
cat /output/entry.txt
```

Output is deterministic — repeated runs produce byte-identical files.
