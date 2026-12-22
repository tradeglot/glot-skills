<!-- tradeglot:header -->
<div align="center">

# Glot Skills

**Agent Skills that teach AI assistants to write correct Glot code the first time.**

[![Status](https://img.shields.io/badge/status-in%20development-lightgrey)](#status)
[![License](https://img.shields.io/badge/license-Apache%202.0-blue)](LICENSE)
[![Part of TradeGlot](https://img.shields.io/badge/part%20of-TradeGlot-0b1f3a)](https://github.com/tradeglot)

[Language spec](https://github.com/tradeglot/glot-spec) · [All repositories](https://github.com/tradeglot) · [tradeglot.com](https://tradeglot.com)

</div>
<!-- /tradeglot:header -->

Skills that teach AI assistants to write Glot correctly the first time. Glot is a new trading language that models have not learned, so these skills give an assistant the rules, the patterns and the checks to run. They follow the Agent Skills format: a folder with a `SKILL.md`.

<a id="status"></a>

> **Status: in development.** Glot is not released yet; the skills follow the current draft of the language and will change with it.

| Skill | Use when |
| --- | --- |
| [`glot-write-code`](skills/glot-write-code/SKILL.md) | Writing or editing Glot indicators and strategies |
| [`glot-convert-pine`](skills/glot-convert-pine/SKILL.md) | Moving a TradingView Pine Script to Glot |
| [`glot-backtest-honestly`](skills/glot-backtest-honestly/SKILL.md) | Running, optimizing or explaining a backtest |
| [`glot-fix-errors`](skills/glot-fix-errors/SKILL.md) | A check, run or backtest fails with a `GLT-` code |
| [`agent-risk-limits`](skills/agent-risk-limits/SKILL.md) | An assistant can trade on an exchange account and must check each order against written limits |
| [`position-size`](skills/position-size/SKILL.md) | Working out an order size from equity, risk per order and the stop, fitted to lot and minimum rules |
| [`trade-journal`](skills/trade-journal/SKILL.md) | Recording why each order was placed and reviewing past trades |
| [`strategy-check`](skills/strategy-check/SKILL.md) | Reviewing a strategy or bot workflow for common flaws before it runs |

Skills show the assistant how; the Glot MCP server (`glot-mcp`) lets it check code, convert and backtest for real. The two work best together.

## Install

Copy the folders you want into your assistant's skills folder, for example for Claude Code:

```bash
cp -r skills/* ~/.claude/skills/
```

## Rules every skill keeps

- Check code with the Glot tools before showing it; never invent syntax the spec does not define.
- AI never places a real-money order, and a language model is never in the real-time decision loop.
- No profit promises: a backtest describes the past, and trading involves risk of loss.

## Check

Every `glot` code block in a skill must parse with the Glot grammar (copied in `vendor/glot-spec/`):

```bash
python3 -m venv .venv && .venv/bin/pip install lark==1.3.1
.venv/bin/python scripts/check_skills.py               # front matter and grammar
.venv/bin/python scripts/check_skills.py --glot glot   # also glot check on whole programs
```

Contributions need a signed [CLA](CLA.md); see [CONTRIBUTING.md](CONTRIBUTING.md). Names and logos: [TRADEMARKS.md](TRADEMARKS.md).

<!-- tradeglot:footer -->
## Part of the Glot language project

Glot is the trading language of [TradeGlot](https://tradeglot.com), the platform that connects traders' accounts, code and AI tools in one place. Glot brings Pine Script and MQL ideas into one deterministic, AI-friendly language; try it in [Glot Studio (Beta)](https://studio-preview.tradeglot.com/). Everything here is in development and may change before 1.0.

<details>
<summary>All open repositories</summary>

| Area | Repository | What it is |
| --- | --- | --- |
| Language and standards | [glot-spec](https://github.com/tradeglot/glot-spec) | The language specification and grammar |
|  | [tgs](https://github.com/tradeglot/tgs) | TradeGlot Standards and conformance suites |
| Formats and protocols | [glot-engine-protocol](https://github.com/tradeglot/glot-engine-protocol) | Front end to engine protocol and TypeScript client |
|  | [glot-report-schema](https://github.com/tradeglot/glot-report-schema) | Backtest report format and validator |
|  | [glot-candle-format](https://github.com/tradeglot/glot-candle-format) | Market data format and Python library |
| Building blocks | [glot-charts](https://github.com/tradeglot/glot-charts) | Financial chart library for the web |
|  | [glot-extension-api](https://github.com/tradeglot/glot-extension-api) | API for Glot Studio extensions |
|  | [glot-extension-samples](https://github.com/tradeglot/glot-extension-samples) | Sample extensions |
|  | [glot-studio](https://github.com/tradeglot/glot-studio) | Open web IDE for Glot |
|  | [glot-sdk](https://github.com/tradeglot/glot-sdk) | TypeScript, Python and Go SDKs |
| AI and learning | [glot-mcp](https://github.com/tradeglot/glot-mcp) | MCP server interface for AI assistants |
|  | [mcp-hub](https://github.com/tradeglot/mcp-hub) | Hosted TradeGlot MCP server: setup and tools |
|  | **glot-skills** (this repository) | Agent Skills for writing Glot |
|  | [glot-examples](https://github.com/tradeglot/glot-examples) | Sample indicators and strategies |
|  | [vscode-glot](https://github.com/tradeglot/vscode-glot) | VS Code extension |

</details>
<!-- /tradeglot:footer -->
