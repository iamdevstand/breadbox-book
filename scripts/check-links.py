#!/usr/bin/env python3
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1] / "src"
pattern = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+[^)]*)?\)")
missing = []

for page in sorted(root.rglob("*.md")):
    for target in pattern.findall(page.read_text()):
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        path = target.split("#", 1)[0]
        if not path:
            continue
        if not (page.parent / path).resolve().exists():
            missing.append((page.relative_to(root), target))

if missing:
    for page, target in missing:
        print(f"{page}: missing {target}")
    sys.exit(1)

print("all Markdown links resolve")
