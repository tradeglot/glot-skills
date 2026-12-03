# One command an agent runs before reporting done.
set shell := ["bash", "-euo", "pipefail", "-c"]

check: skills hygiene

# Needs: python3 -m venv .venv && .venv/bin/pip install lark==1.3.1
skills:
    @.venv/bin/python scripts/check_skills.py

hygiene:
    @python3 scripts/check_repo_hygiene.py
    @python3 scripts/check_public.py | tail -n 20
