#!/usr/bin/env python3
"""Scan a text or Markdown file for commonly confused English words and repeated words."""

import argparse
import re
from pathlib import Path

RULES = [
    (r"\birregardless\b", "Use 'regardless' instead of 'irregardless'."),
    (r"\beffect\s+our\b|\beffect\s+the\b", "Check 'affect' (verb) vs 'effect' (noun)."),
    (r"\binsure\s+a\b|\binsure\s+that\b", "Usually 'ensure' (make certain), not 'insure' (insurance)."),
    (r"\bloose\s+the\b|\bloose\s+your\b", "Usually 'lose' (misplace/fail), not 'loose' (not tight)."),
    (r"\byour\s+advise\b|\bgood\s+advise\b", "'Advice' is the noun; 'advise' is the verb."),
    (r"\bcompliment\s+each\s+other\b", "Check 'complement' (goes well together) vs 'compliment' (praise)."),
    (r"\b(\w+)\s+\1\b", "Repeated consecutive word detected."),
]


def main() -> int:
    parser = argparse.ArgumentParser(description="Lint text/Markdown for common English mistakes.")
    parser.add_argument("file", type=Path, help="Path to .txt or .md file")
    args = parser.parse_args()

    text = args.file.read_text(encoding="utf-8")
    findings = []
    for lineno, line in enumerate(text.splitlines(), start=1):
        for pattern, message in RULES:
            for match in re.finditer(pattern, line, flags=re.IGNORECASE):
                findings.append((lineno, match.group(0), message))

    print(f"Scanned {args.file}: {len(findings)} issue(s) found:")
    for lineno, snippet, msg in findings:
        print(f"  Line {lineno}: '{snippet}' -> {msg}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
