import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
AUDIT = ROOT / "tools" / "translate_hott" / "audit_math_diff.py"


def run_audit(tmp_path: Path, src: str, zh: str) -> dict:
    src_dir = tmp_path / "src"
    zh_dir = tmp_path / "zh"
    report_dir = zh_dir / "reports"
    src_dir.mkdir()
    zh_dir.mkdir()
    report_dir.mkdir()
    (src_dir / "sample.tex").write_text(src, encoding="utf-8")
    (zh_dir / "sample.tex").write_text(zh, encoding="utf-8")
    out_json = report_dir / "audit.json"
    out_md = report_dir / "audit.md"

    result = subprocess.run(
        [
            sys.executable,
            str(AUDIT),
            "--root",
            str(tmp_path),
            "--source-dir",
            str(src_dir),
            "--zh-dir",
            str(zh_dir),
            "--chapters",
            "sample.tex",
            "--json-out",
            str(out_json),
            "--md-out",
            str(out_md),
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
    )
    if result.returncode != 0:
        raise AssertionError(result.stderr or result.stdout)
    return json.loads(out_json.read_text(encoding="utf-8"))


class AuditMathDiffTests(unittest.TestCase):
    def test_extracts_outer_display_without_double_counting_inline_math_inside(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            report = run_audit(
                Path(tmp),
                r"Text $A$. \[\text{If $A$, then $B$}\] More $B$.",
                r"文本 $A$. \[\text{若 $A$，则 $B$}\] 更多 $B$.",
            )

        chapter = report["chapters"][0]
        self.assertEqual(chapter["source_count"], 3)
        self.assertEqual(chapter["zh_count"], 3)
        self.assertEqual(chapter["classification_counts"]["safe_text_translation"], 1)

    def test_classifies_text_translation_as_safe(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            report = run_audit(
                Path(tmp),
                r"\begin{align*} A &\to B \quad\text{and}\\ C&\to D.\end{align*}",
                r"\begin{align*} A &\to B \quad\text{且}\\ C&\to D.\end{align*}",
            )

        item = report["chapters"][0]["items"][0]
        self.assertEqual(item["classification"], "safe_text_translation")

    def test_classifies_structural_operator_change_as_broken(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            report = run_audit(
                Path(tmp),
                r"Map $f : A \to B$.",
                r"映射 $f : A 或 B$.",
            )

        item = report["chapters"][0]["items"][0]
        self.assertEqual(item["classification"], "broken")
        self.assertIn("Chinese word inside math structure", item["reasons"][0])

    def test_reports_count_mismatch_as_suspicious_unpaired_item(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            report = run_audit(Path(tmp), r"$A$ and $B$.", r"$A$ 和普通 B.")

        counts = report["chapters"][0]["classification_counts"]
        self.assertEqual(counts["suspicious"], 1)
        self.assertEqual(report["summary"]["source_total"], 2)
        self.assertEqual(report["summary"]["zh_total"], 1)

    def test_realignment_prevents_cascading_mismatches_after_dropped_formula(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            report = run_audit(Path(tmp), r"$A$ then $B$ then $C$.", r"$A$ 然后 $C$.")

        counts = report["chapters"][0]["classification_counts"]
        self.assertEqual(counts["exact"], 2)
        self.assertEqual(counts["suspicious"], 1)
        suspicious = [item for item in report["chapters"][0]["items"] if item["classification"] == "suspicious"]
        self.assertEqual(suspicious[0]["source"], "$B$")
        self.assertIsNone(suspicious[0]["zh"])


if __name__ == "__main__":
    unittest.main()
