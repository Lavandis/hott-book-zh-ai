import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
CHECK = ROOT / "tools" / "translate_hott" / "check_tex.py"


def run_check(tmp_path: Path, src: str, dst: str) -> dict:
    src_path = tmp_path / "src.tex"
    dst_path = tmp_path / "dst.tex"
    out_path = tmp_path / "report.json"
    src_path.write_text(src, encoding="utf-8")
    dst_path.write_text(dst, encoding="utf-8")

    result = subprocess.run(
        [sys.executable, str(CHECK), str(src_path), str(dst_path), "--json-out", str(out_path)],
        cwd=ROOT,
        text=True,
        capture_output=True,
    )
    if result.returncode not in (0, 1):
        raise AssertionError(result.stderr)
    return json.loads(out_path.read_text(encoding="utf-8"))


class CheckTexTests(unittest.TestCase):
    def test_reports_missing_cross_reference_commands(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            report = run_check(
                Path(tmp),
                r"\section{A}\label{sec:a} See \ref{sec:b} and \cite{abc}.",
                r"\section{甲} See only \label{sec:a}.",
            )

        self.assertFalse(report["ok"])
        self.assertEqual(report["missing"]["ref"], ["sec:b"])
        self.assertEqual(report["missing"]["cite"], ["abc"])

    def test_reports_unbalanced_environment(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            report = run_check(
                Path(tmp),
                r"\begin{theorem}\label{thm:a}Text\end{theorem}",
                r"\begin{theorem}\label{thm:a}文本",
            )

        self.assertFalse(report["ok"])
        self.assertTrue(report["structure"]["environment_errors"])


if __name__ == "__main__":
    unittest.main()
