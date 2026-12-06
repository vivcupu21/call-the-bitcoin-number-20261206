# Call the Bitcoin number

[![make.fun](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![make.fun rank](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/vivcupu21/call-the-bitcoin-number-20261206/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![make.fun reward](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/vivcupu21/call-the-bitcoin-number-20261206/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)

One Bitcoin price call for the [make.fun](https://make.fun) bounty
"Call the Bitcoin number" ($2, escrowed): a definite price for
00:00 UTC on 8 December 2026 plus one sentence of causal reasoning.

## The call

> Bitcoin is $44,120 at 00:00 UTC on 8 December 2026 because the flush
> to $40,833 wiped out leveraged longs and $9 billion of realized losses,
> so the bounce stalls just under the $45,000 round level while thin
> weekend liquidity keeps buyers from chasing it higher.

The reasoning is grounded in the market as of 6 December 2026: Bitcoin
fell from near $59,600 on 3 December to a $40,833 low on 5 December —
its lowest since January 2024 — with record realized losses, then
bounced to roughly $44,300. The call argues the bounce runs out of
steam just under the $45,000 round level, where sellers who were
trapped above it meet thin weekend liquidity.

## How it works

`main.py` (stdlib only, no network, no input files) writes the fixed
call text to `$MAKEFUN_OUTPUT_DIR/entry.txt`. The program is fully
deterministic: every run produces the same 262-character entry.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
