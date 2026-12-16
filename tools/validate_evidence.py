#!/usr/bin/env python3
"""Validate the structure and published blind-key mappings in the evidence corpus.

Run from the repository root:
    python tools/validate_evidence.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ERRORS: list[str] = []
CHECKS = 0


def fail(message: str) -> None:
    ERRORS.append(message)


def main() -> int:
    global CHECKS
    key_files = sorted(
        p for p in ROOT.rglob("*.json")
        if p.name in {"key.json", "blind-key.json"}
        and ".git" not in p.parts
    )
    if not key_files:
        fail("No key.json or blind-key.json files found.")

    for path in key_files:
        CHECKS += 1
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeError, json.JSONDecodeError) as exc:
            fail(f"{path.relative_to(ROOT)}: invalid JSON ({exc})")
            continue

        if not isinstance(data, dict) or not data:
            fail(f"{path.relative_to(ROOT)}: expected a non-empty JSON object.")
            continue

        if not all(isinstance(k, str) and isinstance(v, str) for k, v in data.items()):
            fail(f"{path.relative_to(ROOT)}: keys and values must be strings.")
            continue

        if len(set(data.values())) != len(data):
            fail(f"{path.relative_to(ROOT)}: duplicate response mapping values.")

        # Mapping targets are retained as tokens in raw-response filenames or paths.
        corpus = path.parent
        corpus_files = [
            p.relative_to(corpus).as_posix()
            for p in corpus.rglob("*") if p.is_file() and p != path
        ]
        for label, target in data.items():
            CHECKS += 1
            if not any(target in candidate for candidate in corpus_files):
                fail(
                    f"{path.relative_to(ROOT)}: mapping {label!r} -> {target!r} "
                    "has no matching file/path in this evidence folder."
                )

    print(f"Evidence structure checks: {CHECKS}")
    print(f"Key files inspected: {len(key_files)}")
    if ERRORS:
        print(f"FAIL: {len(ERRORS)} problem(s)")
        for error in ERRORS:
            print(f"- {error}")
        return 1

    print("PASS: JSON keys parse, mappings are unique, and every target token "
          "appears in the corresponding evidence folder.")
    print("NOTE: This is a structural check, not a test of experimental validity, "
          "blinding, scoring accuracy, or scientific correctness.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
