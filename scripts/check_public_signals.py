#!/usr/bin/env python3
"""Fail if public signals drift from Core Pro's version source or coverage gate.

This repository does not invent a live feed. CI fetches version.py and the
Core Pro workflow, then this checker refuses a mismatch or a handwritten
coverage / liveness claim.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

VERSION_RE = re.compile(r'^VERSION\s*=\s*"([^"]+)"\s*$', re.M)
FORBIDDEN = (
    "Signals-Live",
    "Typical Confidence",
    "CI green",
    "100% coverage",
)


def extract_version(version_py: str) -> str:
    match = VERSION_RE.search(version_py)
    if not match:
        raise ValueError("version.py has no VERSION assignment")
    return match.group(1)


def check(root: Path, version_py: str, workflow: str) -> list[str]:
    errors: list[str] = []
    try:
        version = extract_version(version_py)
    except ValueError as exc:
        return [str(exc)]
    readme = (root / "README.md").read_text(encoding="utf-8")
    status = (root / "STATUS.md").read_text(encoding="utf-8")
    if version not in readme:
        errors.append(f"README.md missing Core Pro version {version}")
    if version not in status:
        errors.append(f"STATUS.md missing Core Pro version {version}")
    blob = readme + "\n" + status
    for phrase in FORBIDDEN:
        if phrase in blob:
            errors.append(f"unsupported claim present: {phrase}")
    if "--cov-fail-under=100" not in workflow:
        errors.append("Core Pro workflow does not enforce --cov-fail-under=100")
    if "contents: read" not in workflow:
        errors.append("Core Pro workflow missing contents: read")
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--version-py", type=Path, required=True)
    parser.add_argument("--core-workflow", type=Path, required=True)
    args = parser.parse_args(argv)
    errors = check(
        args.root,
        args.version_py.read_text(encoding="utf-8"),
        args.core_workflow.read_text(encoding="utf-8"),
    )
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print("public signals aligned")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
