#!/usr/bin/env python3
"""Input router skeleton for AI_TOP_100 p02.

This file does not solve the problem.
It inspects `raw/p02/`, records inventory to `work/p02/`,
and produces only a conservative candidate problem type.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
PROBLEM_DIR = Path(__file__).resolve().parent
PROBLEM_ID = PROBLEM_DIR.name
RAW_DIR = ROOT / "raw" / PROBLEM_ID
WORK_DIR = ROOT / "work" / PROBLEM_ID

IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".webp", ".bmp", ".gif", ".tif", ".tiff"}
VIDEO_SUFFIXES = {".mp4", ".mov", ".mkv", ".webm"}
AUDIO_SUFFIXES = {".mp3", ".wav", ".m4a", ".aac", ".flac"}
PDF_SUFFIXES = {".pdf"}
DATA_SUFFIXES = {".json", ".jsonl", ".csv", ".tsv", ".parquet", ".xlsx", ".xls"}
TEXT_SUFFIXES = {".txt", ".md", ".docx"}


@dataclass
class Context:
    raw_dir: Path
    work_dir: Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Inspect p02 inputs and route the problem type.")
    parser.add_argument("--raw-dir", type=Path, default=RAW_DIR)
    parser.add_argument("--work-dir", type=Path, default=WORK_DIR)
    return parser.parse_args()


def ensure_work_dir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)


def collect_inventory(raw_dir: Path) -> list[dict[str, Any]]:
    if not raw_dir.exists():
        return []

    items: list[dict[str, Any]] = []
    for path in sorted(raw_dir.rglob("*")):
        if path.is_file():
            items.append(
                {
                    "path": str(path.relative_to(raw_dir)),
                    "suffix": path.suffix.lower(),
                    "size_bytes": path.stat().st_size,
                }
            )
    return items


def summarize_suffixes(inventory: list[dict[str, Any]]) -> dict[str, int]:
    counts = Counter(item["suffix"] for item in inventory)
    return dict(sorted(counts.items()))


def classify_from_inventory(inventory: list[dict[str, Any]]) -> dict[str, str]:
    if not inventory:
        return {
            "status": "pending_input",
            "problem_type": "unknown",
            "template": "unknown",
            "reason": "raw/p02/ is missing or empty",
        }

    suffixes = {item["suffix"] for item in inventory}
    has_images = bool(suffixes & IMAGE_SUFFIXES)
    has_video_or_audio = bool(suffixes & (VIDEO_SUFFIXES | AUDIO_SUFFIXES))
    has_pdf = bool(suffixes & PDF_SUFFIXES)
    has_data = bool(suffixes & DATA_SUFFIXES)
    has_text = bool(suffixes & TEXT_SUFFIXES)

    if has_video_or_audio:
        return {
            "status": "candidate",
            "problem_type": "multimedia_analysis",
            "template": "영상 / 멀티미디어 분석",
            "reason": "video or audio input detected; keep multimedia routing as the safest default",
        }

    if suffixes and suffixes <= IMAGE_SUFFIXES:
        return {
            "status": "candidate",
            "problem_type": "image_ocr_or_visual_reasoning",
            "template": "이미지 OCR / 표 읽기",
            "reason": "all detected files are image-like inputs",
        }

    if has_pdf and not (has_text or has_data or has_images):
        return {
            "status": "candidate",
            "problem_type": "document_pdf_search",
            "template": "PDF / 문서 탐색",
            "reason": "pdf input detected without stronger conflicting signal",
        }

    if has_data and not (has_text or has_pdf or has_images):
        return {
            "status": "candidate",
            "problem_type": "structured_data_analysis",
            "template": "대용량 데이터 분석",
            "reason": "structured data files detected without document-like ambiguity",
        }

    if has_text:
        return {
            "status": "candidate",
            "problem_type": "document_or_rule_based",
            "template": "unknown",
            "reason": "text-like inputs detected; keep manual review before selecting a template",
        }

    return {
        "status": "candidate",
        "problem_type": "manual_review_required",
        "template": "unknown",
        "reason": "file types alone are insufficient for safe routing; manual review required",
    }


def write_router_report(
    work_dir: Path,
    inventory: list[dict[str, Any]],
    suffix_summary: dict[str, int],
    classification: dict[str, str],
) -> Path:
    report_path = work_dir / "router_report.json"
    payload = {
        "problem_id": PROBLEM_ID,
        "inventory_count": len(inventory),
        "suffix_summary": suffix_summary,
        "classification": classification,
        "files": inventory,
    }
    report_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return report_path


def main() -> int:
    args = parse_args()
    ctx = Context(raw_dir=args.raw_dir, work_dir=args.work_dir)
    ensure_work_dir(ctx.work_dir)

    inventory = collect_inventory(ctx.raw_dir)
    suffix_summary = summarize_suffixes(inventory)
    classification = classify_from_inventory(inventory)
    report_path = write_router_report(ctx.work_dir, inventory, suffix_summary, classification)

    print(f"[info] raw_dir={ctx.raw_dir}")
    print(f"[info] inventory_count={len(inventory)}")
    print(f"[info] classification_status={classification['status']}")
    print(f"[info] problem_type={classification['problem_type']}")
    print(f"[info] template={classification['template']}")
    print(f"[info] router_report={report_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
