#!/usr/bin/env python3
"""List every var(--x) used in the mockups whose token is never defined.

Definition scope matches how a browser resolves custom properties for these
static pages: a token counts as defined if tokens.css declares it, or if the
same file declares it (each mockup screen is its own document; nothing is
shared between HTML files except tokens.css, which every screen links).

Usage:
    python3 scripts/check_tokens.py          # check every HTML file and tokens.css
    python3 scripts/check_tokens.py FILE...  # check specific files

Exit status: 0 when nothing is undefined, 1 when at least one file has a
bare var(--x). Names with an inline fallback — var(--x, anything) — are
listed as warnings, not errors, because the browser renders the fallback.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOKENS = ROOT / "mockups" / "tokens.css"

VAR_USE = re.compile(r"var\(\s*(--[a-zA-Z0-9_-]+)(\s*,[^)]*)?\)")
VAR_DEF = re.compile(r"(--[a-zA-Z0-9_-]+)\s*:")


def uses_and_defs(text):
    used = {}   # name -> list of 1-based line numbers
    warned = []
    for lineno, line in enumerate(text.splitlines(), 1):
        for m in VAR_USE.finditer(line):
            name, fallback = m.group(1), m.group(2)
            used.setdefault(name, []).append(lineno)
            if fallback is not None:
                warned.append((name, lineno))
    defined = set(m.group(1) for m in VAR_DEF.finditer(text))
    return used, warned, defined


def check_file(path, tokens_defined):
    text = path.read_text(encoding="utf-8")
    defined = tokens_defined | set(VAR_DEF.findall(text))
    used, warned, _ = uses_and_defs(text)
    undefined = sorted(
        (name, lines) for name, lines in used.items() if name not in defined
    )
    return undefined, warned


def main(argv):
    if len(argv) > 1:
        files = [Path(a) for a in argv[1:]]
    else:
        files = sorted((ROOT / "mockups").glob("*.html")) + sorted(
            p for p in (ROOT / "mockups").glob("*.css")
        ) + [ROOT / "index.html"]
    if not TOKENS.exists():
        print(f"missing {TOKENS}", file=sys.stderr)
        return 2
    tokens_text = TOKENS.read_text(encoding="utf-8")
    tokens_defined = set(VAR_DEF.findall(tokens_text))

    total = 0
    for path in files:
        if path == TOKENS:
            continue
        undefined, _ = check_file(path, tokens_defined)
        rel = path.relative_to(ROOT) if path.is_relative_to(ROOT) else path
        for name, lines in undefined:
            for ln in lines:
                print(f"{rel}:{ln}: {name}")
                total += 1
    print(f"\n{total} undefined var() use(s).")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
