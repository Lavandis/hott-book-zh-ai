#!/usr/bin/env python3
"""Translate one HoTT LaTeX file with Codex CLI while preserving TeX structure."""

from __future__ import annotations

import argparse
import subprocess
import textwrap
from pathlib import Path


DEFAULT_MODEL = "gpt-5.5"


def read_glossary(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.exists() else ""


def build_prompt(source: Path, output: Path, glossary: str) -> str:
    return textwrap.dedent(
        f"""
        你正在翻译 HoTT Book 的一个 LaTeX 源文件。

        源文件: {source}
        输出文件: {output}

        请直接读取源文件并把完整中文译文写入输出文件。必须遵守：
        - 保留 LaTeX 结构、命令名、数学公式、label/ref/cite/index 的机器内容。
        - 翻译正文、标题、脚注、图表说明、习题文字等自然语言为现代中文。
        - 不要改动源文件，不要删除宏，不要解释过程。
        - 长文件可分段处理，但输出文件必须是完整可编译的 .tex。
        - 术语优先使用下列术语表：

        {glossary}
        """
    ).strip()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--glossary", type=Path, default=Path("zh/glossary.yaml"))
    parser.add_argument("--model", default=DEFAULT_MODEL)
    parser.add_argument("--log", type=Path)
    args = parser.parse_args()

    args.output.parent.mkdir(parents=True, exist_ok=True)
    prompt = build_prompt(args.source, args.output, read_glossary(args.glossary))
    cmd = [
        "/home/lavanend/.npm-global/bin/codex",
        "exec",
        "--sandbox",
        "workspace-write",
        "--skip-git-repo-check",
        "--cd",
        str(Path.cwd()),
        "--model",
        args.model,
    ]
    result = subprocess.run(cmd, input=prompt, text=True, capture_output=True)
    if args.log:
        args.log.parent.mkdir(parents=True, exist_ok=True)
        args.log.write_text(
            "COMMAND:\n" + " ".join(cmd) + " < prompt-on-stdin>\n\nSTDOUT:\n" + result.stdout + "\nSTDERR:\n" + result.stderr,
            encoding="utf-8",
        )
    if result.returncode != 0:
        print(result.stderr)
        return result.returncode
    if not args.output.exists():
        print(f"translation command exited 0 but did not create {args.output}")
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
