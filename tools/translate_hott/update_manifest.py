#!/usr/bin/env python3
"""Update zh/manifest.json from translation outputs and check reports."""

from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path


CORE_FILES = [
    "preface.tex",
    "introduction.tex",
    "basics.tex",
    "logic.tex",
    "equivalences.tex",
    "induction.tex",
    "hits.tex",
    "homotopy.tex",
    "categories.tex",
    "setmath.tex",
    "reals.tex",
    "hlevels.tex",
    "formal.tex",
    "preliminaries.tex",
    "exercise_solutions.tex",
    "back.tex",
    "front.tex",
    "blurb.tex",
    "errata.tex",
]


def load_json(path: Path) -> dict:
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return {}


def write_json(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def status_for(root: Path, filename: str) -> dict:
    src = root / filename
    dst = root / "zh" / filename
    report_path = root / "zh" / "reports" / f"{Path(filename).stem}.check.json"
    check_report = load_json(report_path)
    exists = dst.exists()
    item = {
        "source": filename,
        "translated": str(Path("zh") / filename),
        "source_bytes": src.stat().st_size if src.exists() else None,
        "translated_bytes": dst.stat().st_size if exists else 0,
        "status": "translated" if exists else "pending",
        "check_report": str(report_path.relative_to(root)) if report_path.exists() else None,
        "check_ok": check_report.get("ok") if check_report else None,
        "updated_at": datetime.now(timezone.utc).isoformat(),
    }
    if exists and check_report and not check_report.get("ok"):
        item["status"] = "needs_attention"
    return item


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--manifest", type=Path, default=Path("zh/manifest.json"))
    parser.add_argument("files", nargs="*", default=CORE_FILES)
    args = parser.parse_args()

    root = args.root.resolve()
    manifest_path = args.manifest if args.manifest.is_absolute() else root / args.manifest
    manifest = load_json(manifest_path)
    manifest["generated_at"] = datetime.now(timezone.utc).isoformat()
    manifest["core_files"] = {filename: status_for(root, filename) for filename in args.files}
    write_json(manifest_path, manifest)
    print(manifest_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
