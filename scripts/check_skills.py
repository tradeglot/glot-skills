#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Check every skill.

1. skills/<name>/SKILL.md has front matter with `name` equal to the folder and a `description`
   (one line, at most 1,024 characters, no angle brackets).
2. Every ```glot block parses with the Glot grammar (vendor/glot-spec). A block that starts
   with `glot <version>` is parsed as a whole file, any other block as a fragment.
3. With --glot PATH, whole-file blocks are also checked with that glot tool.

Usage: python3 scripts/check_skills.py [--glot PATH]   (needs: pip install lark)
"""
from __future__ import annotations

import argparse
import importlib.util
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VENDOR = ROOT / "vendor" / "glot-spec"
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
BLOCK_RE = re.compile(r"^```glot[^\n]*\n(.*?)^```", re.S | re.M)


def front_matter(text: str) -> dict[str, str] | None:
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---\n", 4)
    if end < 0:
        return None
    fields = {}
    for line in text[4:end].splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            fields[k.strip()] = v.strip()
    return fields


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--glot")
    a = ap.parse_args()
    from lark import Lark
    from lark.exceptions import LarkError

    spec = importlib.util.spec_from_file_location("check_grammar", VENDOR / "check_grammar.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    grammar = mod.ebnf_to_lark((VENDOR / "grammar.ebnf").read_text(encoding="utf-8"))
    parsers = {s: Lark(grammar, start=s, parser="earley", lexer="dynamic", ambiguity="resolve")
               for s in ("file", "fragment")}

    problems, blocks = [], 0
    skills = sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir())
    for d in skills:
        md = d / "SKILL.md"
        if not md.exists():
            problems.append(f"{d.name}: SKILL.md missing")
            continue
        text = md.read_text(encoding="utf-8")
        fm = front_matter(text)
        if fm is None:
            problems.append(f"{d.name}: no front matter")
            continue
        if fm.get("name") != d.name or not NAME_RE.match(d.name):
            problems.append(f"{d.name}: front matter name must equal the kebab-case folder name")
        desc = fm.get("description", "")
        if not desc or len(desc) > 1024 or "<" in desc or ">" in desc:
            problems.append(f"{d.name}: description missing, too long or has angle brackets")
        for m in BLOCK_RE.finditer(text):
            blocks += 1
            line = text[: m.start()].count("\n") + 2
            code = m.group(1)
            src = mod.preprocess(code)
            whole = src.lstrip().startswith("glot ")
            try:
                parsers["file" if whole else "fragment"].parse(src)
            except LarkError as exc:
                problems.append(f"{d.name}/SKILL.md:{line}: {str(exc).strip().splitlines()[0]}")
                continue
            if a.glot and whole:
                with tempfile.NamedTemporaryFile("w", suffix=".glot", delete=False) as f:
                    f.write(code)
                p = subprocess.run([a.glot, "check", f.name], capture_output=True, text=True)
                if p.returncode:
                    problems.append(f"{d.name}/SKILL.md:{line}: glot check: {p.stdout.strip()[:200]}")
    for p in problems:
        print(p)
    print(f"check_skills: {len(skills)} skills, {blocks} glot blocks, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
