#!/usr/bin/env python3
"""Check Cell Press length limits in the manuscript sources.

Summary <= 150 words, 3-4 Highlights of <= 85 characters each (including
spaces), eTOC blurb <= 50 words. Text is read between the BEGIN/END marker
comments in sections/00-summary.tex and sections/00-submission-items.tex.
LaTeX commands are stripped before counting, so counts are approximate.
Exit code 1 if a limit is exceeded. Run from the repository root:
    python3 scripts/check-cellpress.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def block(path, name):
    text = (ROOT / path).read_text(encoding="utf-8")
    m = re.search(rf"%\s*BEGIN {name}\s*\n(.*?)%\s*END {name}", text, re.S)
    if not m:
        sys.exit(f"Markers BEGIN/END {name} not found in {path}")
    return m.group(1)


def plain(tex):
    tex = re.sub(r"(?<!\\)%.*", "", tex)                 # comments
    tex = re.sub(r"\\(begin|end)\{[^}]*\}", "", tex)
    tex = re.sub(r"\\(cite|citeneeded|label|cref)\w*(\{[^}]*\})?", "", tex)
    tex = re.sub(r"\\(placeholder|textbf|textit|emph|gene)\{", "{", tex)
    tex = re.sub(r"\\[a-zA-Z]+\*?", " ", tex)              # other commands
    tex = tex.replace("~", " ").replace("{", "").replace("}", "")
    tex = tex.replace("\\", "")
    return re.sub(r"\s+", " ", tex).strip()


problems = []

summary = plain(block("sections/00-summary.tex", "SUMMARY"))
n = len(summary.split())
print(f"Summary: {n} words (limit 150)")
if n > 150:
    problems.append("Summary is longer than 150 words")

items = [plain(i) for i in
         block("sections/00-submission-items.tex", "HIGHLIGHTS").split(r"\item")[1:]]
print(f"Highlights: {len(items)} (3-4 required)")
if not 3 <= len(items) <= 4:
    problems.append("Use 3 or 4 highlights")
for k, h in enumerate(items, 1):
    print(f"  {k}. {len(h)} characters (limit 85): {h}")
    if len(h) > 85:
        problems.append(f"Highlight {k} is longer than 85 characters")

etoc = plain(block("sections/00-submission-items.tex", "ETOC"))
n = len(etoc.split())
print(f"eTOC blurb: {n} words (limit 50)")
if n > 50:
    problems.append("eTOC blurb is longer than 50 words")

for p in problems:
    print(f"::warning::{p}" if "GITHUB_ACTIONS" in __import__("os").environ else f"WARNING: {p}")
sys.exit(1 if problems else 0)
