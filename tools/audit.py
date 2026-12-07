#!/usr/bin/env python3
"""List colours a prototype uses that are not design-system tokens.

Runs locally and costs no AI tokens. Use it before a design is frozen, and when
deciding what to add to the design system.

Usage:  python3 tools/audit.py                      (all live prototypes)
        python3 tools/audit.py features/x/prototype.html
"""
import collections, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
HEX = re.compile(r"#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b")


def norm(h):
    h = h.lower()
    return "#" + "".join(c * 2 for c in h[1:]) if len(h) == 4 else h


tokens = {norm(h) for h in HEX.findall((ROOT / "design-system/tokens.css").read_text())}
tokens |= {"#ffffff", "#000000"}

files = [pathlib.Path(f) for f in sys.argv[1:]] or sorted((ROOT / "features").glob("[!_]*/prototype*.html"))
for f in files:
    text = re.sub(r"data:[^\"')]+", "", f.read_text())  # skip embedded images and fonts
    off = collections.Counter(norm(h) for h in HEX.findall(text) if norm(h) not in tokens)
    used = len({norm(h) for h in HEX.findall(text)})
    print(f"\n{f.relative_to(ROOT) if f.is_absolute() else f}: {used} colours, {len(off)} not in tokens")
    for h, n in off.most_common(12):
        print(f"  {h}  x{n}")
    if len(off) > 12:
        print(f"  ... and {len(off) - 12} more")
