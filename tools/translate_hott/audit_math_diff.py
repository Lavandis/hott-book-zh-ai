#!/usr/bin/env python3
"""Audit math fragments between English HoTT sources and Chinese translations."""

from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


DEFAULT_CHAPTERS = [
    "introduction.tex",
    "preliminaries.tex",
    "basics.tex",
    "logic.tex",
    "equivalences.tex",
    "induction.tex",
    "hits.tex",
    "hlevels.tex",
    "homotopy.tex",
    "categories.tex",
    "setmath.tex",
    "reals.tex",
    "formal.tex",
]

MATH_ENVS = {
    "equation",
    "equation*",
    "align",
    "align*",
    "gather",
    "gather*",
    "multline",
    "multline*",
    "narrowmultline",
    "narrowmultline*",
    "mathpar",
    "mathpar*",
    "mathparpagebreakable",
    "mathparpagebreakable*",
}

CLASSIFICATIONS = [
    "exact",
    "whitespace_only",
    "safe_text_translation",
    "punctuation_or_spacing",
    "suspicious",
    "broken",
]

BEGIN_ENV_RE = re.compile(r"\\begin\s*\{([^{}]+)\}")
COMMAND_RE = re.compile(r"\\[A-Za-z@]+|\\.")
TEXT_COMMANDS = {
    "text",
    "mbox",
    "intertext",
    "shortintertext",
    "textrm",
    "textit",
    "textbf",
    "emph",
    "tag",
}
STRUCTURAL_COMMANDS = {
    "to",
    "mapsto",
    "prod",
    "sum",
    "eqv",
    "eqvspaced",
    "jdeq",
    "defeq",
    "ct",
    "ap",
    "apfunc",
    "apdfunc",
    "idtoeqv",
    "ua",
    "lam",
    "prd",
    "tprd",
    "sm",
    "tsm",
    "hfib",
    "hfiber",
    "idtype",
    "idtypevar",
    "equiv",
    "simeq",
}
CHINESE_RE = re.compile(r"[\u3400-\u9fff]")
POLLUTION_WORD_RE = re.compile(r"[\u3400-\u9fff]*(?:或|且|不是|定义)[\u3400-\u9fff]*")


@dataclass(frozen=True)
class MathFragment:
    kind: str
    content: str
    start: int
    end: int
    line: int


@dataclass(frozen=True)
class FragmentFeatures:
    key: str
    whitespace: str
    punctuation: str
    delimiter: str
    structural_commands: frozenset[str]
    has_pollution: bool


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def line_number(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def find_matching_end(text: str, env: str, body_start: int) -> int:
    begin_re = re.compile(rf"\\begin\s*\{{{re.escape(env)}\}}")
    end_re = re.compile(rf"\\end\s*\{{{re.escape(env)}\}}")
    depth = 1
    pos = body_start
    while depth:
        begin_match = begin_re.search(text, pos)
        end_match = end_re.search(text, pos)
        if not end_match:
            return -1
        if begin_match and begin_match.start() < end_match.start():
            depth += 1
            pos = begin_match.end()
            continue
        depth -= 1
        pos = end_match.end()
    return pos


def collect_env_ranges(text: str) -> list[tuple[int, int, str]]:
    ranges: list[tuple[int, int, str]] = []
    pos = 0
    while True:
        match = BEGIN_ENV_RE.search(text, pos)
        if not match:
            break
        env = match.group(1)
        if env not in MATH_ENVS:
            pos = match.end()
            continue
        end = find_matching_end(text, env, match.end())
        if end == -1:
            end = match.end()
        ranges.append((match.start(), end, f"env:{env}"))
        pos = max(end, match.end())
    return ranges


def in_ranges(index: int, ranges: Iterable[tuple[int, int, str]]) -> bool:
    return any(start <= index < end for start, end, _kind in ranges)


def collect_display_ranges(text: str, occupied: list[tuple[int, int, str]]) -> list[tuple[int, int, str]]:
    ranges: list[tuple[int, int, str]] = []
    pos = 0
    while True:
        start = text.find(r"\[", pos)
        if start == -1:
            break
        if in_ranges(start, occupied):
            pos = start + 2
            continue
        end = text.find(r"\]", start + 2)
        if end == -1:
            ranges.append((start, start + 2, "display"))
            pos = start + 2
            continue
        ranges.append((start, end + 2, "display"))
        pos = end + 2
    return ranges


def collect_inline_ranges(text: str, occupied: list[tuple[int, int, str]]) -> list[tuple[int, int, str]]:
    ranges: list[tuple[int, int, str]] = []
    pos = 0
    while True:
        start = text.find(r"\ensuremath", pos)
        if start == -1:
            break
        if in_ranges(start, occupied):
            pos = start + len(r"\ensuremath")
            continue
        arg_start = start + len(r"\ensuremath")
        while arg_start < len(text) and text[arg_start].isspace():
            arg_start += 1
        if arg_start < len(text) and text[arg_start] == "{":
            end = find_matching_brace(text, arg_start)
            if end != -1:
                ranges.append((start, end + 1, "inline:ensuremath"))
                pos = end + 1
                continue
        pos = start + len(r"\ensuremath")
    pos = 0
    while pos < len(text):
        start = text.find("$", pos)
        if start == -1:
            break
        if start > 0 and text[start - 1] == "\\":
            pos = start + 1
            continue
        if in_ranges(start, occupied):
            pos = start + 1
            continue
        end = start + 1
        while True:
            end = text.find("$", end)
            if end == -1:
                ranges.append((start, start + 1, "inline"))
                return ranges
            if text[end - 1] != "\\":
                ranges.append((start, end + 1, "inline"))
                pos = end + 1
                break
            end += 1
    return ranges


def extract_math_fragments(text: str) -> list[MathFragment]:
    ranges = collect_env_ranges(text)
    ranges.extend(collect_display_ranges(text, ranges))
    ranges.extend(collect_inline_ranges(text, ranges))
    ranges.sort(key=lambda item: item[0])
    return [
        MathFragment(kind=kind, content=text[start:end], start=start, end=end, line=line_number(text, start))
        for start, end, kind in ranges
    ]


def normalize_whitespace(value: str) -> str:
    return re.sub(r"\s+", " ", value).strip()


def normalize_spacing_and_punctuation(value: str) -> str:
    value = normalize_whitespace(value)
    value = value.translate(str.maketrans({"，": ",", "。": ".", "；": ";", "：": ":", "（": "(", "）": ")"}))
    value = re.sub(r"\s*([{}()[\],.;:=+\-*/&])\s*", r"\1", value)
    value = re.sub(r"\s*(\\[A-Za-z@]+)\s*", r"\1", value)
    value = re.sub(r"\s+", "", value)
    return value.strip()


def strip_outer_delimiters(fragment: str) -> str:
    stripped = fragment.strip()
    if stripped.startswith("$") and stripped.endswith("$") and len(stripped) >= 2:
        return stripped[1:-1]
    if stripped.startswith(r"\[") and stripped.endswith(r"\]"):
        return stripped[2:-2]
    ensure_match = re.match(r"\\ensuremath\s*\{(.*)\}\s*$", stripped, re.DOTALL)
    if ensure_match:
        return ensure_match.group(1)
    env_match = re.match(r"\\begin\s*\{([^{}]+)\}(.*)\\end\s*\{\1\}\s*$", stripped, re.DOTALL)
    if env_match:
        return env_match.group(2)
    return stripped


def command_names(value: str) -> list[str]:
    names: list[str] = []
    for match in COMMAND_RE.finditer(value):
        token = match.group(0)
        if len(token) > 1 and token[1].isalpha():
            names.append(token[1:])
        else:
            names.append(token)
    return names


def strip_text_command_bodies(value: str) -> str:
    result: list[str] = []
    index = 0
    while index < len(value):
        matched = False
        for command in TEXT_COMMANDS:
            prefix = "\\" + command
            if not value.startswith(prefix, index):
                continue
            after = index + len(prefix)
            while after < len(value) and value[after].isspace():
                after += 1
            if after >= len(value) or value[after] != "{":
                continue
            close = find_matching_brace(value, after)
            if close == -1:
                continue
            result.append(prefix + "{TEXT}")
            index = close + 1
            matched = True
            break
        if not matched:
            result.append(value[index])
            index += 1
    return "".join(result)


def find_matching_brace(value: str, open_index: int) -> int:
    depth = 0
    escaped = False
    for index in range(open_index, len(value)):
        char = value[index]
        if escaped:
            escaped = False
            continue
        if char == "\\":
            escaped = True
            continue
        if char == "{":
            depth += 1
        elif char == "}":
            depth -= 1
            if depth == 0:
                return index
    return -1


def structural_signature(value: str) -> str:
    value = strip_outer_delimiters(value)
    value = strip_text_command_bodies(value)
    value = normalize_spacing_and_punctuation(value)
    value = re.sub(r"[\u3400-\u9fff]+", "CJK", value)
    value = strip_terminal_display_punctuation(value)
    return value


def strip_terminal_display_punctuation(value: str) -> str:
    previous = None
    while previous != value:
        previous = value
        value = re.sub(r"([}\])A-Za-z0-9_'\\])([.,，。])(?=(?:\\end\{[^{}]+\})?$)", r"\1", value)
        value = re.sub(r"([}\])A-Za-z0-9_'\\])([.,，。])(?=\\\\|\\notag|\\qedhere|$)", r"\1", value)
    return value


def alignment_key(fragment: MathFragment) -> str:
    return structural_signature(fragment.content)


def align_fragments(src_fragments: list[MathFragment], zh_fragments: list[MathFragment]) -> list[tuple[MathFragment | None, MathFragment | None]]:
    aligned: list[tuple[MathFragment | None, MathFragment | None]] = []
    i = j = 0
    while i < len(src_fragments) and j < len(zh_fragments):
        src = src_fragments[i]
        zh = zh_fragments[j]
        if strong_alignment_match(src, zh):
            aligned.append((src, zh))
            i += 1
            j += 1
            continue

        src_skip = find_strong_match(src, zh_fragments, j + 1)
        zh_skip = find_strong_match(zh, src_fragments, i + 1)
        if src_skip is not None and (zh_skip is None or src_skip <= zh_skip):
            for skipped in range(j, src_skip):
                aligned.append((None, zh_fragments[skipped]))
            aligned.append((src, zh_fragments[src_skip]))
            i += 1
            j = src_skip + 1
            continue
        if zh_skip is not None:
            for skipped in range(i, zh_skip):
                aligned.append((src_fragments[skipped], None))
            aligned.append((src_fragments[zh_skip], zh))
            i = zh_skip + 1
            j += 1
            continue

        if should_pair_positionally(src, zh):
            aligned.append((src, zh))
            i += 1
            j += 1
            continue

        aligned.append((src, zh))
        i += 1
        j += 1

    while i < len(src_fragments):
        aligned.append((src_fragments[i], None))
        i += 1
    while j < len(zh_fragments):
        aligned.append((None, zh_fragments[j]))
        j += 1
    return aligned


def fragment_features(fragment: MathFragment) -> FragmentFeatures:
    content = fragment.content
    commands = frozenset(name for name in command_names(content) if name in STRUCTURAL_COMMANDS)
    return FragmentFeatures(
        key=alignment_key(fragment),
        whitespace=normalize_whitespace(content),
        punctuation=normalize_spacing_and_punctuation(content),
        delimiter=delimiter_kind(content),
        structural_commands=commands,
        has_pollution=has_pollution_word_outside_text(content),
    )


def substitution_cost(src: FragmentFeatures, zh: FragmentFeatures) -> int:
    if src.key == zh.key:
        return 0
    if src.whitespace == zh.whitespace:
        return 1
    if src.punctuation == zh.punctuation:
        return 2
    if src.delimiter != zh.delimiter:
        return 45
    if zh.has_pollution:
        return 30
    if src.structural_commands != zh.structural_commands:
        return 35
    return 30


def strong_alignment_match(src: MathFragment, zh: MathFragment) -> bool:
    src_feature = fragment_features(src)
    zh_feature = fragment_features(zh)
    if src_feature.key == zh_feature.key:
        return True
    if src_feature.whitespace == zh_feature.whitespace:
        return True
    if src_feature.punctuation == zh_feature.punctuation:
        return True
    return False


def should_pair_positionally(src: MathFragment, zh: MathFragment) -> bool:
    src_feature = fragment_features(src)
    zh_feature = fragment_features(zh)
    if src_feature.delimiter == zh_feature.delimiter and src_feature.structural_commands == zh_feature.structural_commands:
        return True
    if src.kind == zh.kind and not src_feature.structural_commands and not zh_feature.structural_commands:
        return True
    return False


def find_strong_match(fragment: MathFragment, candidates: list[MathFragment], start: int, window: int = 6) -> int | None:
    end = min(len(candidates), start + window)
    for index in range(start, end):
        if strong_alignment_match(fragment, candidates[index]) and (
            index == start or is_informative_alignment(fragment, candidates[index])
        ):
            return index
    return None


def is_informative_alignment(src: MathFragment, zh: MathFragment) -> bool:
    key = alignment_key(src)
    if len(key) >= 8:
        return True
    if any(name in STRUCTURAL_COMMANDS for name in command_names(src.content + zh.content)):
        return True
    return False


def align_fragments_lcs_fallback(src_fragments: list[MathFragment], zh_fragments: list[MathFragment]) -> list[tuple[MathFragment | None, MathFragment | None]]:
    src_keys = [alignment_key(fragment) for fragment in src_fragments]
    zh_keys = [alignment_key(fragment) for fragment in zh_fragments]
    src_len = len(src_fragments)
    zh_len = len(zh_fragments)
    lengths = [[0] * (zh_len + 1) for _ in range(src_len + 1)]

    for i in range(src_len - 1, -1, -1):
        src_key = src_keys[i]
        for j in range(zh_len - 1, -1, -1):
            if src_key == zh_keys[j]:
                lengths[i][j] = lengths[i + 1][j + 1] + 1
            else:
                lengths[i][j] = max(lengths[i + 1][j], lengths[i][j + 1])

    anchors: list[tuple[int, int]] = []
    i = j = 0
    while i < src_len and j < zh_len:
        if src_keys[i] == zh_keys[j]:
            anchors.append((i, j))
            i += 1
            j += 1
        elif lengths[i + 1][j] >= lengths[i][j + 1]:
            i += 1
        else:
            j += 1

    aligned: list[tuple[MathFragment | None, MathFragment | None]] = []
    prev_src = 0
    prev_zh = 0
    for src_anchor, zh_anchor in anchors:
        aligned.extend(pair_gap(src_fragments[prev_src:src_anchor], zh_fragments[prev_zh:zh_anchor]))
        aligned.append((src_fragments[src_anchor], zh_fragments[zh_anchor]))
        prev_src = src_anchor + 1
        prev_zh = zh_anchor + 1
    aligned.extend(pair_gap(src_fragments[prev_src:], zh_fragments[prev_zh:]))
    return aligned


def pair_gap(src_gap: list[MathFragment], zh_gap: list[MathFragment]) -> list[tuple[MathFragment | None, MathFragment | None]]:
    aligned: list[tuple[MathFragment | None, MathFragment | None]] = []
    paired = min(len(src_gap), len(zh_gap))
    for index in range(paired):
        aligned.append((src_gap[index], zh_gap[index]))
    for index in range(paired, len(src_gap)):
        aligned.append((src_gap[index], None))
    for index in range(paired, len(zh_gap)):
        aligned.append((None, zh_gap[index]))
    return aligned


def has_cjk_outside_text(value: str) -> bool:
    stripped = strip_text_command_bodies(value)
    return bool(CHINESE_RE.search(stripped))


def has_pollution_word_outside_text(value: str) -> bool:
    stripped = strip_text_command_bodies(value)
    return bool(POLLUTION_WORD_RE.search(stripped))


def delimiter_kind(value: str) -> str:
    stripped = value.strip()
    if stripped.startswith("$"):
        return "inline"
    if stripped.startswith(r"\ensuremath"):
        return "inline"
    if stripped.startswith(r"\["):
        return "display"
    env_match = re.match(r"\\begin\s*\{([^{}]+)\}", stripped)
    if env_match:
        return f"env:{env_match.group(1)}"
    return "unknown"


def classify_pair(src: MathFragment | None, zh: MathFragment | None) -> tuple[str, list[str]]:
    if src is None or zh is None:
        return "broken", ["math fragment count mismatch left this item unpaired"]

    src_content = src.content
    zh_content = zh.content
    if src_content == zh_content:
        return "exact", []
    if normalize_whitespace(src_content) == normalize_whitespace(zh_content):
        return "whitespace_only", ["only whitespace differs"]

    reasons: list[str] = []
    if delimiter_kind(src_content) != delimiter_kind(zh_content):
        reasons.append(f"math fragment kind changed: {delimiter_kind(src_content)} -> {delimiter_kind(zh_content)}")

    src_commands = Counter(command_names(src_content))
    zh_commands = Counter(command_names(zh_content))
    missing_commands = sorted((src_commands - zh_commands).elements())
    extra_commands = sorted((zh_commands - src_commands).elements())
    missing_structural = sorted(set(missing_commands) & STRUCTURAL_COMMANDS)
    extra_structural = sorted(set(extra_commands) & STRUCTURAL_COMMANDS)

    if has_pollution_word_outside_text(zh_content):
        reasons.append("Chinese word inside math structure outside text commands")
    elif has_cjk_outside_text(zh_content):
        reasons.append("Chinese text appears outside recognized text commands")

    if missing_structural or extra_structural:
        reasons.append(
            "structural macro set changed"
            f" (missing={missing_structural or []}, extra={extra_structural or []})"
        )

    if normalize_spacing_and_punctuation(src_content) == normalize_spacing_and_punctuation(zh_content):
        if reasons:
            return "suspicious", reasons
        return "punctuation_or_spacing", ["only punctuation or spacing differs"]

    if structural_signature(src_content) == structural_signature(zh_content):
        return "safe_text_translation", ["only recognized text-command contents differ"]

    if reasons:
        if any("Chinese word inside math structure" in reason for reason in reasons):
            return "broken", reasons
        return "suspicious", reasons

    src_sig = structural_signature(src_content)
    zh_sig = structural_signature(zh_content)
    if len(src_sig) and len(zh_sig):
        src_lines = src_sig.count(r"\\")
        zh_lines = zh_sig.count(r"\\")
        if src_lines != zh_lines:
            return "suspicious", [f"display row separator count changed: source={src_lines}, zh={zh_lines}"]

    return "suspicious", ["math content changed beyond whitespace/text/punctuation heuristics"]


def snippet(value: str, limit: int = 500) -> str:
    normalized = value.strip()
    if len(normalized) <= limit:
        return normalized
    return normalized[: limit - 3] + "..."


def audit_chapter(root: Path, source_dir: Path, zh_dir: Path, chapter: str) -> dict:
    src_path = source_dir / chapter
    zh_path = zh_dir / chapter
    src_text = read_text(src_path)
    zh_text = read_text(zh_path)
    src_fragments = extract_math_fragments(src_text)
    zh_fragments = extract_math_fragments(zh_text)
    src_inventory = Counter(alignment_key(fragment) for fragment in src_fragments)
    zh_inventory = Counter(alignment_key(fragment) for fragment in zh_fragments)
    missing_inventory_report = src_inventory - zh_inventory
    extra_inventory_report = zh_inventory - src_inventory
    missing_inventory_work = missing_inventory_report.copy()
    extra_inventory_work = extra_inventory_report.copy()
    items: list[dict] = []
    counts: Counter[str] = Counter()

    for index, (src, zh) in enumerate(align_fragments(src_fragments, zh_fragments)):
        if src is None or zh is None:
            classification, reasons = classify_unpaired_with_inventory(src, zh, missing_inventory_work, extra_inventory_work)
        else:
            classification, reasons = classify_pair(src, zh)
        counts[classification] += 1
        item = {
            "index": index + 1,
            "classification": classification,
            "reasons": reasons,
            "source_kind": src.kind if src else None,
            "zh_kind": zh.kind if zh else None,
            "source_line": src.line if src else None,
            "zh_line": zh.line if zh else None,
            "source": snippet(src.content) if src else None,
            "zh": snippet(zh.content) if zh else None,
        }
        items.append(item)

    return {
        "chapter": chapter,
        "source_path": str(src_path.relative_to(root) if src_path.is_relative_to(root) else src_path),
        "zh_path": str(zh_path.relative_to(root) if zh_path.is_relative_to(root) else zh_path),
        "source_count": len(src_fragments),
        "zh_count": len(zh_fragments),
        "classification_counts": {name: counts.get(name, 0) for name in CLASSIFICATIONS},
        "inventory_differences": {
            "missing_from_zh": [
                {"count": count, "formula": key}
                for key, count in sorted(missing_inventory_report.items(), key=lambda item: (-item[1], item[0]))
            ],
            "extra_in_zh": [
                {"count": count, "formula": key}
                for key, count in sorted(extra_inventory_report.items(), key=lambda item: (-item[1], item[0]))
            ],
        },
        "items": items,
    }


def classify_unpaired_with_inventory(
    src: MathFragment | None,
    zh: MathFragment | None,
    missing_inventory: Counter[str],
    extra_inventory: Counter[str],
) -> tuple[str, list[str]]:
    if src is not None:
        key = alignment_key(src)
        if missing_inventory[key] > 0:
            missing_inventory[key] -= 1
            if missing_inventory[key] <= 0:
                del missing_inventory[key]
            if is_obviously_broken_unpaired(src):
                return "broken", ["display/math environment formula is missing from the Chinese normalized math inventory"]
            return "suspicious", ["formula is missing from the Chinese normalized math inventory"]
        return "suspicious", ["sequence alignment left this source formula unpaired, but it exists elsewhere in the Chinese chapter"]

    if zh is not None:
        key = alignment_key(zh)
        if extra_inventory[key] > 0:
            extra_inventory[key] -= 1
            if extra_inventory[key] <= 0:
                del extra_inventory[key]
            if is_obviously_broken_unpaired(zh):
                return "broken", ["display/math environment formula is extra in the Chinese normalized math inventory"]
            return "suspicious", ["formula is extra in the Chinese normalized math inventory"]
        return "suspicious", ["sequence alignment left this Chinese formula unpaired, but it exists elsewhere in the source chapter"]

    return "broken", ["internal alignment error produced an empty pair"]


def is_obviously_broken_unpaired(fragment: MathFragment) -> bool:
    if fragment.kind.startswith("env:") or fragment.kind == "display":
        signature = alignment_key(fragment)
        return len(signature) >= 80 and bool(set(command_names(fragment.content)) & STRUCTURAL_COMMANDS)
    return False


def build_report(root: Path, source_dir: Path, zh_dir: Path, chapters: list[str]) -> dict:
    chapter_reports = [audit_chapter(root, source_dir, zh_dir, chapter) for chapter in chapters]
    summary_counts: Counter[str] = Counter()
    source_total = 0
    zh_total = 0
    for chapter in chapter_reports:
        source_total += chapter["source_count"]
        zh_total += chapter["zh_count"]
        summary_counts.update(chapter["classification_counts"])
    high_risk = sorted(
        chapter_reports,
        key=lambda chapter: (
            chapter["classification_counts"]["broken"],
            chapter["classification_counts"]["suspicious"],
        ),
        reverse=True,
    )
    actionable_high_risk = sorted(
        chapter_reports,
        key=lambda chapter: actionable_suspicious_count(chapter),
        reverse=True,
    )
    return {
        "summary": {
            "source_total": source_total,
            "zh_total": zh_total,
            "classification_counts": {name: summary_counts.get(name, 0) for name in CLASSIFICATIONS},
            "highest_risk_chapters": [
                {
                    "chapter": chapter["chapter"],
                    "broken": chapter["classification_counts"]["broken"],
                    "suspicious": chapter["classification_counts"]["suspicious"],
                }
                for chapter in high_risk[:5]
            ],
            "highest_actionable_suspicious_chapters": [
                {
                    "chapter": chapter["chapter"],
                    "actionable_suspicious": actionable_suspicious_count(chapter),
                    "suspicious": chapter["classification_counts"]["suspicious"],
                }
                for chapter in actionable_high_risk[:5]
            ],
        },
        "chapters": chapter_reports,
    }


def actionable_suspicious_count(chapter: dict) -> int:
    return sum(
        1
        for item in chapter["items"]
        if item["classification"] == "suspicious" and not is_alignment_noise(item)
    )


def markdown_report(report: dict) -> str:
    lines = [
        "# HoTT Chinese Math Diff Audit",
        "",
        "## Summary",
        "",
        f"- Source math fragments: {report['summary']['source_total']}",
        f"- Chinese math fragments: {report['summary']['zh_total']}",
        "",
        "| Classification | Count |",
        "| --- | ---: |",
    ]
    for name, count in report["summary"]["classification_counts"].items():
        lines.append(f"| `{name}` | {count} |")

    lines.extend(["", "## Chapter Counts", "", "| Chapter | Source | Chinese | exact | whitespace | safe text | punctuation | suspicious | broken |", "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"])
    for chapter in report["chapters"]:
        counts = chapter["classification_counts"]
        lines.append(
            f"| {chapter['chapter']} | {chapter['source_count']} | {chapter['zh_count']} | "
            f"{counts['exact']} | {counts['whitespace_only']} | {counts['safe_text_translation']} | "
            f"{counts['punctuation_or_spacing']} | {counts['suspicious']} | {counts['broken']} |"
        )

    lines.extend(["", "## Highest Risk Chapters", ""])
    for chapter in report["summary"]["highest_risk_chapters"]:
        lines.append(f"- `{chapter['chapter']}`: broken={chapter['broken']}, suspicious={chapter['suspicious']}")
    lines.extend(["", "## Highest Actionable Suspicious Chapters", ""])
    for chapter in report["summary"]["highest_actionable_suspicious_chapters"]:
        lines.append(
            f"- `{chapter['chapter']}`: actionable_suspicious={chapter['actionable_suspicious']}, "
            f"total_suspicious={chapter['suspicious']}"
        )

    lines.extend(["", "## Broken Items", ""])
    append_items(lines, report, "broken")
    lines.extend(["", "## Suspicious Items", ""])
    append_suspicious_items(lines, report)

    lines.extend(["", "## Top Priority Suggestions", ""])
    broken_total = report["summary"]["classification_counts"]["broken"]
    suspicious_total = report["summary"]["classification_counts"]["suspicious"]
    if broken_total:
        lines.append(f"- Review and fix the {broken_total} `broken` item(s) before relying on the PDF.")
    else:
        lines.append("- No automatically broken formula pair remains after this audit run.")
    if suspicious_total:
        lines.append(f"- Manually inspect high-risk `suspicious` items, starting with highest risk chapters above.")
    else:
        lines.append("- No `suspicious` formula pair remains.")
    lines.append("- Treat `safe_text_translation` as low risk unless the translated prose inside `\\text{...}` changes mathematical meaning.")
    return "\n".join(lines) + "\n"


def append_items(lines: list[str], report: dict, classification: str) -> None:
    found = False
    for chapter in report["chapters"]:
        for item in chapter["items"]:
            if item["classification"] != classification:
                continue
            found = True
            append_one_item(lines, chapter, item)
    if not found:
        lines.append("- None.")


def append_suspicious_items(lines: list[str], report: dict) -> None:
    alignment_noise = 0
    actionable: list[tuple[dict, dict]] = []
    representative_noise: list[tuple[dict, dict]] = []
    for chapter in report["chapters"]:
        chapter_noise = 0
        for item in chapter["items"]:
            if item["classification"] != "suspicious":
                continue
            if is_alignment_noise(item):
                alignment_noise += 1
                chapter_noise += 1
                if chapter_noise <= 2:
                    representative_noise.append((chapter, item))
            else:
                actionable.append((chapter, item))

    lines.append(
        f"- Alignment-only suspicious items: {alignment_noise}. "
        "These formulas exist elsewhere in the same chapter inventory; inspect the JSON for the full list."
    )
    lines.append(f"- Actionable suspicious items expanded below: {len(actionable)}.")
    lines.append("")

    for chapter, item in actionable:
        append_one_item(lines, chapter, item)

    if representative_noise:
        lines.extend(["", "### Alignment-Only Representatives", ""])
        for chapter, item in representative_noise[:30]:
            append_one_item(lines, chapter, item)


def is_alignment_noise(item: dict) -> bool:
    reason = "; ".join(item["reasons"])
    return "exists elsewhere" in reason


def append_one_item(lines: list[str], chapter: dict, item: dict) -> None:
    lines.extend(
        [
            f"### {chapter['chapter']} #{item['index']}",
            "",
            f"- Source line: {item['source_line']}",
            f"- Chinese line: {item['zh_line']}",
            f"- Reason: {'; '.join(item['reasons'])}",
            "",
            "Source:",
            "",
            "```tex",
            item["source"] or "",
            "```",
            "",
            "Chinese:",
            "",
            "```tex",
            item["zh"] or "",
            "```",
            "",
        ]
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--source-dir", type=Path, default=None)
    parser.add_argument("--zh-dir", type=Path, default=None)
    parser.add_argument("--chapters", nargs="+", default=DEFAULT_CHAPTERS)
    parser.add_argument("--json-out", type=Path, default=None)
    parser.add_argument("--md-out", type=Path, default=None)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    root = args.root.resolve()
    source_dir = (args.source_dir or root).resolve()
    zh_dir = (args.zh_dir or root / "zh").resolve()
    json_out = args.json_out or zh_dir / "reports" / "math_diff_audit.json"
    md_out = args.md_out or zh_dir / "reports" / "math_diff_audit.md"

    report = build_report(root, source_dir, zh_dir, args.chapters)
    json_out.parent.mkdir(parents=True, exist_ok=True)
    json_out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    md_out.parent.mkdir(parents=True, exist_ok=True)
    md_out.write_text(markdown_report(report), encoding="utf-8")

    counts = report["summary"]["classification_counts"]
    print(
        "Math diff audit written: "
        f"{json_out} and {md_out}; "
        f"broken={counts['broken']}, suspicious={counts['suspicious']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
