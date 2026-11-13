#!/usr/bin/env python3
"""Small dependency-free audit for active Remotion semantic compositions."""

from __future__ import annotations

import re
import sys
from pathlib import Path


FORBIDDEN = {
    "WebkitTextStroke": re.compile(r"WebkitTextStroke"),
    "generic CODEX GENERATED slogan": re.compile(r"CODEX\s*GENERATED", re.I),
    "generic TOPIC DETECTED slogan": re.compile(r"TOPIC\s*DETECTED", re.I),
    "index-derived semantic color": re.compile(
        r"(?:index.{0,90}(?:green|red|yellow|success|warning|risk)|"
        r"(?:green|red|yellow|success|warning|risk).{0,90}index)",
        re.I | re.S,
    ),
}

SEQUENCE = re.compile(r"<Sequence\b(?P<attrs>[^>]*)>", re.S)
NUMERIC_PROP = r"\{\s*-?\d+(?:\.\d+)?\s*\}"


def audit(path: Path) -> list[str]:
    source = path.read_text(encoding="utf-8")
    problems: list[str] = []

    for label, pattern in FORBIDDEN.items():
        if pattern.search(source):
            problems.append(f"{path}: forbidden pattern: {label}")

    for number, match in enumerate(SEQUENCE.finditer(source), start=1):
        attrs = match.group("attrs")
        if not re.search(r'\bname\s*=\s*"[^"]+"', attrs):
            problems.append(f"{path}: Sequence #{number} is missing a clear name")
        for prop in ("from", "durationInFrames"):
            value = re.search(rf"\b{prop}\s*=\s*({NUMERIC_PROP})", attrs)
            if value is None:
                problems.append(
                    f"{path}: Sequence #{number} needs numeric literal {prop}"
                )

    return problems


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: audit_remotion_semantics.py <active-composition.tsx> [...]")
        return 2

    all_problems: list[str] = []
    for raw in sys.argv[1:]:
        path = Path(raw)
        if not path.is_file():
            all_problems.append(f"{path}: file not found")
            continue
        all_problems.extend(audit(path))

    if all_problems:
        print("\n".join(f"ERROR: {item}" for item in all_problems))
        return 1

    print(f"Semantic Remotion audit passed for {len(sys.argv) - 1} file(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
