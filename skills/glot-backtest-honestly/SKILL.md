---
name: glot-backtest-honestly
description: Run and explain Glot backtests without overstating them. Use when the user asks to backtest, optimize or judge a Glot strategy, or to read a glot-report.
---

# Backtest honestly

A backtest describes how rules would have behaved on past data. It never predicts results. Your job is to run it correctly and explain it without hiding the weak parts.

## Run

- With the Glot MCP server: `start_backtest` with the source, the bars (CSV) and a profile. **Costs are required:** give `spread`, `slippage` and `commissionPct`, or set `costs = "none"` only when the user asks, and then say the result excludes costs.
- Without it: `glot backtest FILE.glot --data BARS.csv` with cost flags, or `--no-costs` stated out loud.
- Keep the default split: the report always has an in-sample and an out-of-sample part. Optimize only on the in-sample part.

## Read the report (glot-report 1.0)

Lead with these, in this order:

1. `costs.included`: if false, real results would be lower.
2. `trials`: how many parameter sets were tried. Many trials make a good in-sample result likely to be luck.
3. `segments.outOfSample`: trades, net profit, profit factor, maximum drawdown. Fewer than about 30 out-of-sample trades are too few to judge.
4. In-sample versus out-of-sample: a large drop out of sample means the rules fit the past, not a pattern.
5. `repaintCheck`: anything other than `pass` means the strategy may use information it would not have had live.
6. `warnings`: each `GLT-` code with its message.

Show money in the international format (4,116.40) with its currency. Show losses plainly.

## Say it right

| Do | Don't |
| --- | --- |
| "On this data, out of sample, the strategy made 41 trades and lost 2.3% with a maximum drawdown of 8.1%." | "This strategy makes 20% a year." |
| "The in-sample result came from 120 tried parameter sets, so it is likely overfit." | "Optimized to the best settings." |
| "Past results do not predict future results. Trading involves risk of loss." | Any promise, guarantee or "safe" claim |

## Never

- Never present a backtest as expected future performance, and never promise profit.
- Never place, or offer to place, a real-money order. Glot tools for AI cannot trade, and a language model is never in the real-time decision loop.
