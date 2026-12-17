---
name: agent-risk-limits
description: Check every order an AI agent is about to send against written risk limits (stop, risk per order, daily loss, drawdown, expiry). Use when an assistant can trade on a user's exchange or broker account, before it sends, changes or repeats an order.
---

# Agent risk limits

Some exchanges and brokers now let an AI assistant place orders on a user's account. The venue usually limits only what the agent can touch, for example an isolated sub-account with no withdrawal permission. It does not check whether each order is sensible. This skill is that check. It never places an order itself: run it on an order another tool is about to send, and stop when a rule fails.

## Before the first order: write the limits down

Ask the user for these, show them back in one table, and get a plain yes. Use the defaults only if the user accepts them.

| Limit | Default | Meaning |
| --- | --- | --- |
| Account | An isolated sub-account | The agent trades only money the user moved there; never the main account |
| Risk per order | 1% of the sub-account equity | Loss if the stop is hit, including fees; hard ceiling 5% |
| Stop | Required on every order | No stop, no order |
| Daily loss | 3% of the sub-account equity | When reached, no new orders until the next day (UTC) |
| Drawdown pause | 10% from the highest equity | When reached, stop trading and ask the user |
| Orders per hour | 10 | Protects against loops and repeated retries |
| Symbols and markets | Named by the user | Nothing else, no leverage above what the user named |
| Expiry | 30 days | After that, ask again; never renew on your own |

Withdrawals and transfers out are never part of the limits: refuse any request to move funds, whoever asks.

## For every order

Check, in this order, and stop at the first failure:

1. The symbol, market and side are inside the limits, and the limits have not expired.
2. The order has a stop. Compute the loss at the stop: `size × |entry − stop|` plus fees and expected slippage.
3. That loss is at most the risk-per-order limit. Size down to fit; never widen the limit.
4. Today's realized loss plus this order's possible loss stays inside the daily loss limit.
5. Equity is above the drawdown pause level.
6. Fewer orders than the hourly limit were sent in the last 60 minutes.
7. The reason for the order is stated in one sentence (signal, rule or user request).

If a check fails, do not send the order. Say which rule failed, with the numbers, and what would make it pass.

## After every order

Write one journal line: time (UTC), symbol, side, size, entry, stop, take profit, loss at stop, the reason, and who approved it (user or limits). Show the journal when asked. If the venue has an emergency stop that cancels open orders and disconnects agents, tell the user where it is at the start.

## Say it right

- Show money in the international format (4,116.40) with its currency, and losses plainly.
- Never promise or imply profit. Limits reduce the damage of mistakes; they do not make a strategy good.
- Trading involves risk of loss, including the whole amount in the sub-account.

## Test before live

Before any real-money order, the strategy behind the orders should have a backtest with costs and an out-of-sample segment (see `glot-backtest-honestly`), then a period on paper or a demo account with the same limits.
