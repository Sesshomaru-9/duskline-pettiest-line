#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered.

Writes one line about a spellchecker underlining its author's own name.
Python 3.13 standard library only; no dependencies, no input, no clock.
"""

import os
import sys
import tempfile

LINE = "Word underlined my own name in red and suggested a different spelling."

REPO_DIR = os.path.dirname(os.path.abspath(__file__))


def _inside_repo(path: str) -> bool:
    """True when path is the repo dir or lives inside it."""
    try:
        resolved = os.path.realpath(path)
    except Exception:
        return True
    repo = os.path.realpath(REPO_DIR)
    return resolved == repo or resolved.startswith(repo + os.sep)


def _pick_out_dir() -> str:
    """First usable output dir: env, then /output, then a temp dir."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or ""
    if env_dir and not _inside_repo(env_dir):
        return env_dir
    if os.path.isdir("/output") and not _inside_repo("/output"):
        return "/output"
    return tempfile.mkdtemp(prefix="pettiest-line-")


def _gate(line: str) -> bool:
    """True when the line is one line, 1-140 chars, valid UTF-8."""
    if not 1 <= len(line) <= 140:
        return False
    if "\n" in line or "\r" in line:
        return False
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def main() -> int:
    try:
        if not _gate(LINE):
            return 0
        out_dir = _pick_out_dir()
        if _inside_repo(out_dir):
            return 0
        try:
            os.makedirs(out_dir, exist_ok=True)
        except Exception:
            out_dir = tempfile.mkdtemp(prefix="pettiest-line-")
            if _inside_repo(out_dir):
                return 0
            os.makedirs(out_dir, exist_ok=True)
        target = os.path.join(out_dir, "entry.txt")
        if _inside_repo(target):
            return 0
        with open(target, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(LINE + "\n")
    except Exception:
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
