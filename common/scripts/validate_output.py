#!/usr/bin/env python3
"""Basic submission format validator for AI_TOP_100 workspace."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Validate a submission file.")
    parser.add_argument("path", type=Path, help="Submission file to validate.")
    parser.add_argument(
        "--mode",
        choices=["auto", "json", "text"],
        default="auto",
        help="Expected file mode.",
    )
    parser.add_argument(
        "--top-level",
        choices=["any", "object", "array", "string"],
        default="any",
        help="Expected JSON top-level type.",
    )
    parser.add_argument(
        "--non-empty",
        action="store_true",
        help="Fail if the content is empty.",
    )
    parser.add_argument(
        "--regex",
        help="Regex that the full text content must match.",
    )
    return parser.parse_args()


def detect_mode(path: Path, requested_mode: str) -> str:
    if requested_mode != "auto":
        return requested_mode
    return "json" if path.suffix.lower() == ".json" else "text"


def validate_json(text: str, expected_top_level: str) -> None:
    data = json.loads(text)
    if expected_top_level == "any":
        return
    if expected_top_level == "object" and not isinstance(data, dict):
        raise ValueError("expected top-level JSON object")
    if expected_top_level == "array" and not isinstance(data, list):
        raise ValueError("expected top-level JSON array")
    if expected_top_level == "string" and not isinstance(data, str):
        raise ValueError("expected top-level JSON string")


def validate_text(text: str, non_empty: bool, pattern: str | None) -> None:
    if non_empty and not text.strip():
        raise ValueError("content is empty")
    if pattern and not re.fullmatch(pattern, text.strip(), flags=re.DOTALL):
        raise ValueError("content does not match the required regex")


def main() -> int:
    args = parse_args()
    path = args.path

    if not path.exists():
        print(f"[error] file not found: {path}", file=sys.stderr)
        return 1
    if not path.is_file():
        print(f"[error] not a file: {path}", file=sys.stderr)
        return 1

    text = path.read_text(encoding="utf-8")
    mode = detect_mode(path, args.mode)

    try:
        if mode == "json":
            if args.non_empty and not text.strip():
                raise ValueError("content is empty")
            validate_json(text, args.top_level)
            if args.regex:
                validate_text(text, non_empty=False, pattern=args.regex)
        else:
            validate_text(text, non_empty=args.non_empty, pattern=args.regex)
    except json.JSONDecodeError as exc:
        print(f"[error] invalid JSON: {exc}", file=sys.stderr)
        return 1
    except ValueError as exc:
        print(f"[error] validation failed: {exc}", file=sys.stderr)
        return 1

    print(f"[ok] {path}")
    print(f"[ok] mode={mode}")
    if mode == "json":
        print(f"[ok] top_level={args.top_level}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
