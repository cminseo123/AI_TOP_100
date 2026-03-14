#!/usr/bin/env python3
"""Reusable starter for AI_TOP_100 problem solving.

This script is intentionally conservative:
- reads inputs from raw/
- writes only derived artifacts to work/
- does not guess answers
- can emit a submission template for later filling
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
PROBLEM_DIR = Path(__file__).resolve().parent
PROBLEM_ID = PROBLEM_DIR.name
RAW_DIR = ROOT / "raw" / PROBLEM_ID
WORK_DIR = ROOT / "work" / PROBLEM_ID


@dataclass
class Context:
    problem_id: str
    raw_dir: Path
    work_dir: Path
    output_path: Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Initialize a safe working skeleton for an AI_TOP_100 problem."
    )
    parser.add_argument(
        "--raw-dir",
        type=Path,
        default=RAW_DIR,
        help="Directory containing immutable source files.",
    )
    parser.add_argument(
        "--work-dir",
        type=Path,
        default=WORK_DIR,
        help="Directory for intermediate artifacts.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=PROBLEM_DIR / "submission_template.json",
        help="Path for a submission template or final answer file.",
    )
    parser.add_argument(
        "--init-only",
        action="store_true",
        help="Create inventory and stop without generating a submission template.",
    )
    return parser.parse_args()


def ensure_dirs(ctx: Context) -> None:
    ctx.work_dir.mkdir(parents=True, exist_ok=True)
    ctx.output_path.parent.mkdir(parents=True, exist_ok=True)


def build_inventory(raw_dir: Path) -> list[dict[str, Any]]:
    if not raw_dir.exists():
        return []

    inventory: list[dict[str, Any]] = []
    for path in sorted(raw_dir.rglob("*")):
        if path.is_file():
            inventory.append(
                {
                    "path": str(path.relative_to(raw_dir)),
                    "size_bytes": path.stat().st_size,
                    "suffix": path.suffix.lower(),
                }
            )
    return inventory


def write_inventory(ctx: Context, inventory: list[dict[str, Any]]) -> Path:
    inventory_path = ctx.work_dir / "inventory.json"
    payload = {
        "problem_id": ctx.problem_id,
        "raw_dir": str(ctx.raw_dir),
        "file_count": len(inventory),
        "files": inventory,
    }
    inventory_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return inventory_path


def write_analysis_stub(ctx: Context) -> Path:
    analysis_path = ctx.work_dir / "analysis_notes.md"
    if analysis_path.exists():
        return analysis_path

    analysis_path.write_text(
        "\n".join(
            [
                f"# {ctx.problem_id} Analysis Notes",
                "",
                "## Facts",
                "- Fill in only observations grounded in source data.",
                "",
                "## Open Questions",
                "- Track ambiguities here before writing solver logic.",
                "",
                "## Planned Steps",
                "1. Inspect raw inputs",
                "2. Extract structured evidence into work/",
                "3. Implement deterministic transformation",
                "4. Validate submission format",
                "",
            ]
        ),
        encoding="utf-8",
    )
    return analysis_path


def emit_submission_template(ctx: Context) -> Path:
    if ctx.output_path.exists():
        return ctx.output_path

    template = {
        "status": "template",
        "problem_id": ctx.problem_id,
        "note": "Replace this template with the exact submission format required by the problem.",
        "answer": None,
    }
    ctx.output_path.write_text(json.dumps(template, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return ctx.output_path


def main() -> int:
    args = parse_args()
    ctx = Context(
        problem_id=PROBLEM_ID,
        raw_dir=args.raw_dir,
        work_dir=args.work_dir,
        output_path=args.output,
    )

    ensure_dirs(ctx)
    inventory = build_inventory(ctx.raw_dir)
    inventory_path = write_inventory(ctx, inventory)
    analysis_path = write_analysis_stub(ctx)

    print(f"[info] problem_id={ctx.problem_id}")
    print(f"[info] raw_dir={ctx.raw_dir}")
    print(f"[info] work_dir={ctx.work_dir}")
    print(f"[info] inventory={inventory_path}")
    print(f"[info] analysis_notes={analysis_path}")

    if args.init_only:
        print("[info] init-only mode: no submission template generated")
        return 0

    output_path = emit_submission_template(ctx)
    print(f"[info] submission_template={output_path}")
    print("[warning] solver logic is intentionally not implemented yet")
    return 0


if __name__ == "__main__":
    sys.exit(main())
