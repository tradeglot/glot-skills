---
name: glot-write-code
description: Write or edit Glot indicators and strategies that compile the first time. Use when the user asks for Glot code, a .glot file, or a TradeGlot indicator or strategy.
---

# Write Glot code

Glot is a new trading language, so do not guess from Pine Script or Python habits. Follow these rules, then check the code with the Glot tools before you show it.

## File shape

```glot
glot 0.3

/// One line on what the program does.
indicator "EMA cross" (overlay = true)

input fastLen = 9 (title = "Fast length", min = 1)
input slowLen = 21 (title = "Slow length", min = 2)

let fast = ta.ema(close, fastLen)
let slow = ta.ema(close, slowLen)

plot(fast, "fast", color = color.up)
plot(slow, "slow", color = color.down)
plotshape(fast crosses_over slow, title = "cross up", shape = triangle_up, at = below_bar)
```

- First line `glot 0.3`. Then exactly one header: `indicator` (no orders), `strategy` (orders with `trade.*`), `expert` (event handlers `on_*`) or `library`.
- Blocks use braces; a statement ends at the end of the line. Comments: `//`, `/* */`, `///` for docs.
- Keywords are English only.

## Variables

| Declaration | Use for |
| --- | --- |
| `const` | Compile-time constants |
| `let` | A value recomputed every bar (most code) |
| `mut` | A value changed later in the same bar (`mut x = 1` then `x = 2`) |
| `var` | State kept across bars, initialized once (`var count = 0`, then `count += 1`) |
| `input` | User settings: `input len = 20 (title = "Length", min = 1)`; the type comes from the default |

History: `close[1]` is the previous bar. Index names, not calls: write `let upper = ta.highest(high, 20)` then `upper[1]`.

## Rules the compiler enforces

1. **Stateful calls never go inside a branch or loop** (`GLT-E0201`). `ta.*` functions keep history; compute them at the top level and use the result:
   ```glot
   var oversoldBars = 0
   let r = ta.rsi(close, 14)        // every bar, outside the branch
   if r < 30 { oversoldBars += 1 }  // the branch only uses the result
   ```
   This also covers the right side of `and`, `or`, `??` and both branches of `?:`.
2. **Drawing is top level only** (`GLT-E0611`): `plot`, `plotshape`, `fill` once per bar, never inside `if`.
3. **`na` is a value:** any operation with `na` gives `na`; test with `x is na`; replace with `x ?? 0`.
4. **Orders only in `strategy` or `expert`** (`GLT-E0701`).
5. **`risk_pct` needs a stop** (`GLT-E0301`). Prefer `risk_pct` or `equity_pct`; `lots` makes the bot not portable (`GLT-W0301`). **Write the percent sign:** `risk_pct(1%)`, `input risk = 1% (title = "Risk per trade", min = 0.1%)`. A plain `risk_pct(1.0)` would mean 100% of equity, not 1%.
6. **Units are checked:** price plus a plain number is `GLT-E0801`. Money is exact decimal.
7. Functions take what they need as parameters: `fn range_pct(a: float) -> float { ... }`.

## Orders

```glot
glot 0.3

strategy "SMA cross" (overlay = true, fill = pine, account = netting)

let fast = ta.sma(close, 10)
let slow = ta.sma(close, 30)
let atr = ta.atr(14)

if fast crosses_over slow and position.size == 0 {
    trade.buy(size = risk_pct(1%), sl = dist.price(atr * 2), id = "L", reason = "sma_cross_up")
}
if fast crosses_under slow and position.side == buy {
    trade.close("L", reason = "sma_cross_down")
}
```

- Sizes: `risk_pct(1%)`, `equity_pct(20%)`. Stops and targets are distances (`dist.price(x)`, `dist.points(n)`, `dist.pips(n)`, `dist.atr(len, mult)`) or levels (`level(4100.0)`), measured from the real fill.
- Always give `reason`: it explains each trade and is required to list a strategy.
- `trade.modify(id, sl = ...)`, `trade.close(id, fraction = 50%)`, `trade.close_all(reason = ...)`, `trade.cancel(id)`.
- A `risk { max_daily_loss = 3%, max_open_positions = 1 }` block caps losses; the runtime enforces it before any order.

## Check before you answer

1. With the Glot MCP server: call `compile_check` with the source; fix every diagnostic; for edits to existing code use `apply_edit` and show the diff.
2. Without it: `glot check FILE.glot`.
3. If a feature is not in the spec, say so instead of inventing syntax. Reference: [glot-spec](https://github.com/tradeglot/glot-spec/blob/main/spec/glot-spec-0.3.md), standard library in [stdlib](https://github.com/tradeglot/glot-spec/blob/main/spec/stdlib/README.md).

## Never

- Never place or suggest placing a real-money order on the user's behalf; strategies are run by the user.
- Never promise profit. When you show a strategy, say it is an example and that trading involves risk of loss.
