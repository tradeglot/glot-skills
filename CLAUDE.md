# glot-skills: rules for AI agents and developers

Agent Skills for writing Glot: one folder per skill under `skills/`, each with a `SKILL.md`.

## Commands
| Task | Command |
| --- | --- |
| Check before reporting done | `just check` (front matter, grammar of every glot block, repository checks) |
| Also check whole programs with the tools | `.venv/bin/python scripts/check_skills.py --glot path/to/glot` |
| Refresh the vendored grammar | `scripts/sync-spec.sh ../glot-spec` |
| Setup | `python3 -m venv .venv && .venv/bin/pip install lark==1.3.1` |

## Rules
- Front matter `name` equals the folder name (kebab case); `description` says when to use the skill, one line, under 1,024 characters.
- Every ```` ```glot ```` block parses; whole programs pass `glot check`.
- Content comes from the public glot-spec; link to it instead of copying long tables. When the spec changes, update the skill in the same week.
- When something is solved while building with Glot, write it back into the matching skill.
- Skills never tell an assistant to place real orders, and never promise profit.
- Public repository rules: no internal paths, records or plan details (`python3 scripts/check_public.py`).
- `vendor/glot-spec/` is a copy; never edit it by hand. Docs and commits in US English.
