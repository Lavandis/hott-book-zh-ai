#!/usr/bin/env python3
"""Repair leaked @@P placeholders from an earlier polish pass."""

from __future__ import annotations

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
ZH = ROOT / "zh"

SAME_LINE_CHAPTERS = {"hits"}

DIRECT_REPLACEMENTS = {
    "@@@P0@@-groupoid": "@$\\infty$-groupoid",
    "@@@P0@@-group": "@$\\infty$-group",
    "@@@P0@@-topos": "@$(\\infty,1)$-topos",
    "@@@P0@@-category": "@$(\\infty,1)$-category",
    "@@@P1@@-category": "@$(\\infty,1)$-category",
    "@@@P2@@-category": "@$(\\infty,1)$-category",
    "@@@P3@@-category": "@$(\\infty,1)$-category",
    "@@@P4@@-category": "@$(\\infty,1)$-category",
    "@@@P0@@-sphere": "@$n$-sphere",
    "@@@P1@@-sphere": "@$n$-sphere",
    "@@@P0@@-truncation": "@$n$-truncation",
    "@@@P0@@-type": "@$n$-type",
    "@@@P1@@-type": "@$n$-type",
    "@@@P2@@-type": "@$n$-type",
    "@@@P3@@-type": "@$n$-type",
    "@@@P0@@-connected": "@$n$-connected",
    "@@@P1@@-connected": "@$n$-connected",
    "@@@P2@@-connected": "@$n$-connected",
    "@@@P0@@-truncated": "@$n$-truncated",
    "@@@P0@@-loop": "@$n$-loop",
    "@@@P1@@-loop": "@$n$-loop",
    "@@@P2@@-loop": "@$n$-loop",
    "@@@P0@@-path": "@$n$-path",
    "@@@P1@@-path": "@$n$-path",
    "@@@P2@@-path": "@$n$-path",
    "@@@P3@@-path": "@$n$-path",
    "@@@P0@@-dimensional": "@$n$-dimensional",
    "@@@P1@@-dimensional": "@$n$-dimensional",
    "@@@P0@@-fold": "@$n$-fold",
    "@@@P0@@-abstraction": "@$\\lambda$-abstraction",
    "@@@P1@@-abstraction": "@$\\lambda$-abstraction",
    "@@@P2@@-abstraction": "@$\\lambda$-abstraction",
    "@@@P3@@-abstraction": "@$\\lambda$-abstraction",
    "@@@P0@@-conversion": "@$\\beta$-conversion",
    "@@@P0@@-reduction": "@$\\beta$-reduction",
    "@@@P1@@-reduction": "@$\\beta$-reduction",
    "@@@P0@@-expansion": "@$\\eta$-expansion",
    "@@@P1@@-expansion": "@$\\eta$-expansion",
    "@@@P0@@-frame": "@$\\sigma$-frame",
    "@@@P1@@-frame": "@$\\sigma$-frame",
    "@@@P0@@-net": "@$\\epsilon$-net",
    "@@@P0@@-separation": "@$\\Delta_0$-separation",
    "@@@P11@@": "@$\\Delta_0$",
    "@@@P0@@-pretopos": "@$\\Pi W$-pretopos",
    "@@@P0@@-precategory": "@dagger-precategory",
    "@@@P0@@-structure": "@PH-structure",
    "@@@P0@@-homomorphism": "@Omega-homomorphism",
    "@@@P0@@-algebra": "@$\\nat$-algebra",
    "@@@P0@@-functor": "@$\\infty$-functor",
    "@@@P6@@-morphism": "@$k$-morphism",
    "@@@P0@@": "@$n$",
    "@@@P1@@": "@$n$",
    "@@@P2@@": "@$n$",
    "@@@P3@@": "@$n$",
}

INLINE_MATH_RE = re.compile(r"(?<!\\)\$(?:\\.|[^$])*(?<!\\)\$")


def repair_same_line(chapter: str) -> int:
    src_lines = (ROOT / f"{chapter}.tex").read_text(encoding="utf-8").splitlines(keepends=True)
    dst_path = ZH / f"{chapter}.tex"
    dst_lines = dst_path.read_text(encoding="utf-8").splitlines(keepends=True)
    if len(src_lines) != len(dst_lines):
        return 0
    changed = 0
    for i, line in enumerate(dst_lines):
        if "@@P" not in line:
            continue
        src = src_lines[i]
        if src.lstrip().startswith(("\\index", "\\indexdef", "\\indexsee", "\\symlabel")):
            dst_lines[i] = src
            changed += 1
            continue
        src_math = INLINE_MATH_RE.findall(src)
        if src_math:
            out = line
            for j, math in enumerate(src_math):
                out = out.replace(f"@@P{j}@@", math)
            if out != line:
                dst_lines[i] = out
                changed += 1
    if changed:
        dst_path.write_text("".join(dst_lines), encoding="utf-8")
    return changed


def repair_direct(path: Path) -> int:
    text = path.read_text(encoding="utf-8")
    before = text
    for old, new in DIRECT_REPLACEMENTS.items():
        text = text.replace(old, new)
    text = re.sub(r"@@P\d+@@", "", text)
    if text != before:
        path.write_text(text, encoding="utf-8")
        return 1
    return 0


def main() -> int:
    total = 0
    for chapter in SAME_LINE_CHAPTERS:
        total += repair_same_line(chapter)
    for path in ZH.glob("*.tex"):
        total += repair_direct(path)
    print(f"placeholder repair changes: {total}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
