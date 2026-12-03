---
name: glot-convert-pine
description: Convert TradingView Pine Script (v4 to v6) indicators and strategies to Glot, then fix what the converter reports. Use when the user pastes Pine code or asks to move a TradingView script to Glot.
---

# Convert Pine Script to Glot

## Steps

1. **Run the converter first.** With the Glot MCP server call `convert_code` with `from = "pine"`; without it run `glot convert pine FILE.pine --out FILE.glot --report report.json`. Do not hand-translate a whole script: the converter keeps the exact semantics it can and reports the rest.
2. **Read the report.** Each item says what converted exactly, approximately or not at all, with a line number. Fix the items marked approximate or not converted, one by one.
3. **Check** the result with `compile_check` (or `glot check`).
4. **Compare** if the user has TradingView results: a backtest of the converted strategy with `fill = pine` should match the TradingView "List of trades"; differences point to a construct to review.

## Mappings you will meet

| Pine | Glot |
| --- | --- |
| `//@version=5` + `indicator("T", overlay=true)` | `glot 0.3` + `indicator "T" (overlay = true)` |
| `input.int(14, "Length", minval=1)` | `input len = 14 (title = "Length", min = 1)` |
| `x = a` then `x := b` in one bar | `mut x = a` then `x = b` |
| `var x = 0` | `var x = 0` |
| `nz(x, y)` | `x ?? y` |
| `ta.crossover(a, b)` | `a crosses_over b` |
| `[m, s, h] = ta.macd(...)` | `let m = ta.macd(...)`, then `m.line`, `m.signal`, `m.hist` |
| `request.security(sym, tf, expr)` | `let h4 = data.series(sym, tf, lookahead = off)`, then compute on `h4.close` and so on |
| `strategy.entry("L", strategy.long, ...)` | `trade.buy(id = "L", size = ..., sl = ..., reason = "...")` |
| `strategy.exit(..., loss = n, profit = m)` | `sl = dist.points(n)`, `tp = dist.points(m)` on the order, or `trade.modify` later |
| `strategy.close("L")` | `trade.close("L", reason = "...")` |
| `plotshape(c, style=shape.triangleup, location=location.belowbar)` | `plotshape(c, shape = triangle_up, at = below_bar)` |
| `for i = 0 to n` (includes n) | `for i in 0..=n` |

## Differences that change code

- A `ta.*` call inside `if` is an error in Glot (`GLT-E0201`); Pine only warns. Hoist it above the branch. Code that really relies on Pine's gaps gets `@conditional_state` from the converter.
- `lookahead_on` in a strategy becomes `lookahead = off` (`GLT-E0101`), because it reads the future.
- `qty` in contracts maps to `lots(...)`, which works but is not portable; suggest `risk_pct` with a stop.
- Drawing objects (`label`, `line`, `box`, `table`) and `alertcondition` exist in Glot; check the report for anything the current tools do not draw yet.

Full tables: [compatibility](https://github.com/tradeglot/glot-spec/blob/main/spec/stdlib/compatibility.md) and [conversion examples](https://github.com/tradeglot/glot-spec/blob/main/spec/conversion-examples.md).

TradingView and Pine Script are trademarks of TradingView, Inc.; TradeGlot is not affiliated with TradingView.
