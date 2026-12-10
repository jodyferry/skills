#!/usr/bin/env python3
"""Lint conversion copy for common problems.

Usage:
  python3 lint_copy.py FILE [FILE ...] [--no-dashes] [--banned word1,word2] [--max-words 25]

Checks:
  - vague button labels (Submit, Learn more, Click here, Get started, Sign up alone)
  - banned and filler words (default list plus --banned)
  - em and en dashes, and spaced hyphens, when --no-dashes is set
  - long sentences (more than --max-words words, default 25)
  - unsourced percentages (a % with no "source" or link on the same line)
  - placeholder testimonials ("Lorem", "John Doe", "Jane Doe")
Exits 1 if anything is flagged, so it can run in CI.
"""
import argparse
import re
import sys

DEFAULT_BANNED = [
    "leverage", "unlock", "empower", "seamless", "seamlessly", "robust",
    "cutting-edge", "game-changer", "game changer", "revolutionary",
    "best-in-class", "world-class", "synergy", "delve", "deep dive",
    "elevate", "harness", "streamline", "paradigm", "nestled", "boasts",
    "really", "truly", "incredibly", "genuinely", "very",
]
VAGUE_BUTTONS = [
    r"\bsubmit\b", r"\blearn more\b", r"\bclick here\b",
    r"^\s*get started\s*$", r"^\s*sign up\s*$", r"\bread more\b",
]
PLACEHOLDER_PEOPLE = [r"\blorem\b", r"\bjohn doe\b", r"\bjane doe\b"]


def sentences(text):
    return [s for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]


def lint(path, args, banned):
    problems = []
    in_code = False
    with open(path, encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            if line.strip().startswith("```"):
                in_code = not in_code
                continue
            if in_code:
                continue
            low = line.lower()
            cells = [c.strip() for c in line.split("|")] if "|" in line else [line]
            for cell in cells:
                for pat in VAGUE_BUTTONS:
                    if re.search(pat, cell.lower()):
                        problems.append((n, "vague label", cell[:60]))
            for word in banned:
                if re.search(r"\b" + re.escape(word) + r"\b", low):
                    problems.append((n, "banned word", word))
            if args.no_dashes and re.search(r"[\u2014\u2013]|\s-\s", line):
                problems.append((n, "dash", line.strip()[:60]))
            for s in sentences(re.sub(r"[|*#`]", " ", line)):
                if len(s.split()) > args.max_words:
                    problems.append((n, "long sentence", f"{len(s.split())} words"))
            if re.search(r"\d+(\.\d+)?\s?%", line) and not re.search(
                r"source|http|\]\(|\(.*(survey|study|report)", low
            ):
                problems.append((n, "percent without source", line.strip()[:60]))
            for pat in PLACEHOLDER_PEOPLE:
                if re.search(pat, low):
                    problems.append((n, "placeholder person", pat.strip("\\b")))
    return problems


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("files", nargs="+")
    p.add_argument("--no-dashes", action="store_true", help="flag em dashes, en dashes and spaced hyphens")
    p.add_argument("--banned", default="", help="extra comma-separated banned words")
    p.add_argument("--max-words", type=int, default=25)
    args = p.parse_args()
    banned = DEFAULT_BANNED + [w.strip().lower() for w in args.banned.split(",") if w.strip()]
    total = 0
    for path in args.files:
        for n, kind, detail in lint(path, args, banned):
            print(f"{path}:{n}: {kind}: {detail}")
            total += 1
    print(f"{total} issue(s) found" if total else "No issues found")
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
