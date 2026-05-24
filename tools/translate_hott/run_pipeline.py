#!/usr/bin/env python3
"""Run resumable HoTT Chinese translation pipeline."""

from __future__ import annotations

import argparse
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

from update_manifest import CORE_FILES


def run(cmd: list[str], cwd: Path, allow_fail: bool = False) -> int:
    print("$ " + " ".join(cmd), flush=True)
    result = subprocess.run(cmd, cwd=cwd, text=True)
    if result.returncode and not allow_fail:
        raise SystemExit(result.returncode)
    return result.returncode


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--files", nargs="*", default=["preface.tex", "introduction.tex"])
    parser.add_argument("--all-core", action="store_true")
    parser.add_argument("--skip-existing", action="store_true")
    parser.add_argument("--model", default="gpt-5.5")
    parser.add_argument("--no-translate", action="store_true")
    args = parser.parse_args()

    root = Path.cwd()
    files = CORE_FILES if args.all_core else args.files
    (root / "zh" / "reports").mkdir(parents=True, exist_ok=True)
    (root / "zh" / "pipeline_started_at.txt").write_text(
        datetime.now(timezone.utc).isoformat() + "\n", encoding="utf-8"
    )

    for filename in files:
        src = root / filename
        dst = root / "zh" / filename
        log = root / "zh" / "reports" / f"{Path(filename).stem}.translate.log"
        if not src.exists():
            (root / "zh" / "reports" / f"{Path(filename).stem}.error.txt").write_text(
                f"missing source file: {src}\n", encoding="utf-8"
            )
            continue
        if not args.no_translate and not (args.skip_existing and dst.exists()):
            code = run(
                [
                    sys.executable,
                    "tools/translate_hott/translate_file.py",
                    str(src),
                    str(dst),
                    "--model",
                    args.model,
                    "--log",
                    str(log),
                ],
                root,
                allow_fail=True,
            )
            if code:
                (root / "zh" / "reports" / f"{Path(filename).stem}.error.txt").write_text(
                    f"translation failed with exit code {code}; see {log}\n", encoding="utf-8"
                )
                continue
        if dst.exists():
            run(
                [
                    sys.executable,
                    "tools/translate_hott/check_tex.py",
                    str(src),
                    str(dst),
                    "--json-out",
                    str(root / "zh" / "reports" / f"{Path(filename).stem}.check.json"),
                ],
                root,
                allow_fail=True,
            )

    run([sys.executable, "tools/translate_hott/update_manifest.py"], root)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
