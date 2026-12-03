---
name: glot-fix-errors
description: Explain and fix Glot compiler and runtime errors (GLT- codes). Use when a Glot check, run or backtest fails, or the user pastes a GLT- error.
---

# Fix Glot errors

Every Glot diagnostic has a code `GLT-Ennnn` (error) or `GLT-Wnnnn` (warning), a line and a column. Fix the first error first; later ones are often caused by it. After each fix, check again (`compile_check` or `glot check`).

## Common codes

| Code | Meaning | Fix |
| --- | --- | --- |
| `GLT-E0001` | Syntax error at the reported line and column | Compare with the grammar; common causes: a missing `glot 0.3` line, `let` without a name, Pine syntax (`:=`, `[a, b] =`) |
| `GLT-E0101` | `lookahead = on` in a strategy or expert | Use `lookahead = off` |
| `GLT-E0102` | A higher-timeframe value from a bar that has not closed feeds an order | Use `[1]` or `lookahead = off` |
| `GLT-E0201` | Stateful function (`ta.*`, or a function using `var` or history) called in a branch, loop, right side of `and`/`or`/`??`, or a `?:` branch | Compute it at the top level and use the result inside |
| `GLT-E0202` | Dynamic history index without a cap | `history(x, max = N)` |
| `GLT-E0210` | Invalid length (below 1 or the function's minimum) | Fix the length |
| `GLT-E0212` | A parameter that must stay constant changes per bar | Use a constant or an `input` |
| `GLT-E0301` | `risk_pct` without `sl` | Add a stop |
| `GLT-W0301` | Uses `lots`; the bot is not portable | Use `risk_pct` or `equity_pct` |
| `GLT-E0401` | VM resource limit (steps, memory) | See the performance report; simplify the most expensive spot |
| `GLT-E0501` | Forbidden I/O (files, network, the logged-in account) | Remove it; use `data.*` for market data |
| `GLT-E0611` | Drawing call inside a branch or loop | Call `plot` and friends at the top level; use `na` or a condition color instead |
| `GLT-E0701` | `trade.*` or `risk` in an `indicator` | Change the header to `strategy` |
| `GLT-E0801`, `GLT-E0802` | Unit mismatch (price plus a plain number, comparing different units) | Fix the formula; convert explicitly only if truly intended |
| `GLT-E0803` | Adding `money` and `float` | `money(x, currency)` or `.to_float()` |
| `GLT-E1201` | Backtest without stated costs | Give spread, slippage and commission, or state that costs are excluded |

The full registry with every code: [error-codes.md](https://github.com/tradeglot/glot-spec/blob/main/spec/stdlib/error-codes.md).

## When the tools say a feature is not supported yet

The Glot tools are in development, and some features of the spec do not run yet. Say so plainly, and offer the closest supported form (for example a distance computed from `ta.atr` with `dist.price(atr * 2)` where `dist.atr` is not available). Do not invent syntax.
