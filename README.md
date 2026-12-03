# Glot Skills

Skills that teach AI assistants to write Glot correctly the first time. Glot is a new trading language that models have not learned, so these skills give an assistant the rules, the patterns and the checks to run. They follow the Agent Skills format: a folder with a `SKILL.md`.

> **Status: in development.** Glot is not released yet; the skills follow the current draft of the language and will change with it.

| Skill | Use when |
| --- | --- |
| [`glot-write-code`](skills/glot-write-code/SKILL.md) | Writing or editing Glot indicators and strategies |
| [`glot-convert-pine`](skills/glot-convert-pine/SKILL.md) | Moving a TradingView Pine Script to Glot |
| [`glot-backtest-honestly`](skills/glot-backtest-honestly/SKILL.md) | Running, optimizing or explaining a backtest |
| [`glot-fix-errors`](skills/glot-fix-errors/SKILL.md) | A check, run or backtest fails with a `GLT-` code |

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
