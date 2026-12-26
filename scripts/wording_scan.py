#!/usr/bin/env python3
"""Wording scan: fail if any banned term appears in authored public text."""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
BANNED = [
    r"interview",
    r"survey\s+generator",
    r"csat",
    r"\bnps\b",
    r"ratings",
    r"feedback\s+analytics",
    r"backlink",
    r"dofollow",
    r"nofollow",
    r"\bseo\b",
    r"link\s+building",
    r"ranking",
    r"traffic",
]
TEXT_SUFFIXES = {".py", ".md", ".yaml", ".yml", ".toml", ".txt", ""}
SCAN_FILES = [
    "README.md",
    "LICENSE",
    "pyproject.toml",
    "recipe/meta.yaml",
    "src/rewuu_cli/__init__.py",
    "src/rewuu_cli/cli.py",
    "src/rewuu_cli/__main__.py",
    "tests/test_rewuu_cli.py",
]


def main() -> int:
    hits = []
    for rel in SCAN_FILES:
        p = ROOT / rel
        if not p.exists():
            hits.append(f"MISSING {rel}")
            continue
        for n, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            for pat in BANNED:
                if re.search(pat, line, re.IGNORECASE):
                    hits.append(f"{rel}:{n}: {pat} -> {line.strip()}")
    if hits:
        print("WORDING SCAN FAILED")
        print("\n".join(hits))
        return 1
    print("WORDING SCAN CLEAN (%d files)" % len(SCAN_FILES))
    return 0


if __name__ == "__main__":
    sys.exit(main())
