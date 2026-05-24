#!/usr/bin/env python3
"""Structural checks for translated HoTT LaTeX files."""

from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from pathlib import Path
from typing import Iterable


COMMANDS = ("label", "ref", "cref", "Cref", "autoref", "cite")
COMMAND_RE = {
    name: re.compile(rf"\\{name}\s*\{{([^{{}}]*)\}}", re.DOTALL)
    for name in COMMANDS
}
BEGIN_END_RE = re.compile(r"\\(begin|end)\s*\{([^{}]+)\}")
INLINE_MATH_RE = re.compile(r"(?<!\\)\$(?:\\.|[^$])*(?<!\\)\$", re.DOTALL)
DISPLAY_MATH_RE = re.compile(r"\\\[(.*?)\\\]", re.DOTALL)


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def split_keys(raw: str) -> list[str]:
    return [item.strip() for item in raw.split(",") if item.strip()]


def collect_commands(text: str) -> dict[str, list[str]]:
    found: dict[str, list[str]] = {}
    for command, pattern in COMMAND_RE.items():
        values: list[str] = []
        for match in pattern.finditer(text):
            values.extend(split_keys(match.group(1)))
        found[command] = sorted(set(values))
    return found


def missing_by_command(src: dict[str, list[str]], dst: dict[str, list[str]]) -> dict[str, list[str]]:
    return {
        command: sorted(set(src[command]) - set(dst[command]))
        for command in COMMANDS
    }


def duplicate_values(values: Iterable[str]) -> list[str]:
    counts = Counter(values)
    return sorted(value for value, count in counts.items() if count > 1)


def environment_errors(text: str) -> list[str]:
    stack: list[str] = []
    errors: list[str] = []
    for match in BEGIN_END_RE.finditer(text):
        kind, name = match.group(1), match.group(2)
        if kind == "begin":
            stack.append(name)
            continue
        if not stack:
            errors.append(f"unexpected \\end{{{name}}} at byte {match.start()}")
            continue
        expected = stack.pop()
        if expected != name:
            errors.append(
                f"mismatched environment at byte {match.start()}: "
                f"expected \\end{{{expected}}}, got \\end{{{name}}}"
            )
    for name in reversed(stack):
        errors.append(f"missing \\end{{{name}}}")
    return errors


def bracket_balance_errors(text: str) -> list[str]:
    pairs = {"{": "}", "[": "]", "(": ")"}
    closers = {value: key for key, value in pairs.items()}
    stack: list[tuple[str, int]] = []
    errors: list[str] = []
    escaped = False
    for index, char in enumerate(text):
        if escaped:
            escaped = False
            continue
        if char == "\\":
            escaped = True
            continue
        if char in pairs:
            stack.append((char, index))
        elif char in closers:
            if not stack or stack[-1][0] != closers[char]:
                errors.append(f"unexpected {char!r} at byte {index}")
            else:
                stack.pop()
    for opener, index in stack[-20:]:
        errors.append(f"unclosed {opener!r} from byte {index}")
    return errors


def math_balance_errors(text: str) -> list[str]:
    display_open = text.count(r"\[")
    display_close = text.count(r"\]")
    inline_count = len(re.findall(r"(?<!\\)\$", text))
    errors: list[str] = []
    if display_open != display_close:
        errors.append(f"display math delimiters differ: \\[={display_open}, \\]={display_close}")
    if inline_count % 2:
        errors.append(f"odd number of inline math dollar delimiters: {inline_count}")
    return errors


def compare_math_counts(src_text: str, dst_text: str) -> list[str]:
    errors: list[str] = []
    src_inline = len(INLINE_MATH_RE.findall(src_text))
    dst_inline = len(INLINE_MATH_RE.findall(dst_text))
    src_display = len(DISPLAY_MATH_RE.findall(src_text))
    dst_display = len(DISPLAY_MATH_RE.findall(dst_text))
    if src_inline != dst_inline:
        errors.append(f"inline math count changed: source={src_inline}, translated={dst_inline}")
    if src_display != dst_display:
        errors.append(f"display math count changed: source={src_display}, translated={dst_display}")
    return errors


def build_report(src_path: Path, dst_path: Path) -> dict:
    src_text = read_text(src_path)
    dst_text = read_text(dst_path)
    src_commands = collect_commands(src_text)
    dst_commands = collect_commands(dst_text)
    missing = missing_by_command(src_commands, dst_commands)
    structure = {
        "environment_errors": environment_errors(dst_text),
        "bracket_errors": bracket_balance_errors(dst_text),
        "math_errors": math_balance_errors(dst_text) + compare_math_counts(src_text, dst_text),
    }
    report = {
        "source": str(src_path),
        "translated": str(dst_path),
        "ok": not any(missing.values()) and not any(structure.values()),
        "source_commands": src_commands,
        "translated_commands": dst_commands,
        "missing": missing,
        "extra": {
            command: sorted(set(dst_commands[command]) - set(src_commands[command]))
            for command in COMMANDS
        },
        "structure": structure,
        "bytes": {
            "source": src_path.stat().st_size,
            "translated": dst_path.stat().st_size,
        },
    }
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("translated", type=Path)
    parser.add_argument("--json-out", type=Path)
    args = parser.parse_args()

    report = build_report(args.source, args.translated)
    output = json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True)
    if args.json_out:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(output + "\n", encoding="utf-8")
    print(output)
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
