# Formula Suspicious Fix Report

## Scope and Method

This pass reviewed actionable `suspicious` math-diff items from `zh/reports/math_diff_audit.json` and the expanded Markdown report, with priority on `reals.tex` and other chapters with many actionable items.

For each candidate class, I compared the same English source file with the corresponding `zh/*.tex` context. I only changed cases where a mathematical symbol in a formula-bearing context was clearly altered. Alignment noise, safe natural-language translation inside `\text{...}`, and harmless regrouping such as `$L,R$` for "for all $L$ and $R$" were left unchanged.

## Modified Files

- `zh/hlevels.tex`
- `zh/reals.tex`
- `zh/reports/math_diff_audit_after_fix.json`
- `zh/reports/math_diff_audit_after_fix.md`
- `zh/reports/hlevels.formula_fix.check.json`
- `zh/reports/reals.formula_fix.check.json`
- `zh/reports/formula_suspicious_fix_report.md`

## True Formula Issues Fixed

1. `zh/hlevels.tex:1251`
   - Source context: `hlevels.tex:1883-1888`
   - Problem: index display formulas for a general modality were translated from `$\modal$-connected` and `$\modal$-truncated` to `$n$-connected` and `$n$-truncated`.
   - Fix: restored four index display entries to `$\modal$-connected` / `$\modal$-truncated`.

2. `zh/hlevels.tex:1372`
   - Source context: `hlevels.tex:2077-2081`
   - Problem: index display formulas for `$f$-local` were translated to `$n$-local`.
   - Fix: restored two index display entries to `$f$-local`.

3. `zh/reals.tex:1168`
   - Source context: `reals.tex:1321-1323`
   - Problem: index display formula for the Cauchy reals triangle inequality used `$\mathbb{R}$` instead of source `$\RC$`.
   - Fix: restored the index display formula to `$\RC$`.

Total fixed true formula/display-symbol issues: 7.

## Safe Differences and False Positives

Common safe categories left unchanged:

- Sequence-alignment noise where the same normalized formula exists elsewhere in the same chapter.
- Natural Chinese translations inside `\text{...}` or prose-bearing display environments, e.g. "is an equivalence class of" translated inside `\text{...}`.
- Harmless regrouping of adjacent short variables, such as translating "for all $L$ and $R$" as "对所有 $L,R$".
- Index or prose display differences that do not change the mathematical object.
- Existing `check_tex.py` bracket warnings from its simple delimiter scan; these were not used as a reason to change valid LaTeX structure.

## Needs Human Attention

- `reals.tex:2087-2088` vs `zh/reals.tex:1915-1916`: the source has `x_\eta < \eta + x_\eta`, while the Chinese has `x_\epsilon < \eta + x_\eta`. In context, the preceding inequality is `x_\eta < \epsilon + x_\epsilon`, so the Chinese version appears mathematically symmetric and may be correcting a source typo. I did not change the translation back to the source wording.

## Verification

- Math audit:
  - Command: `python3 tools/translate_hott/audit_math_diff.py --root . --source-dir . --zh-dir zh --json-out zh/reports/math_diff_audit_after_fix.json --md-out zh/reports/math_diff_audit_after_fix.md`
  - Result: `broken=0`, `suspicious=1855`.
  - Before: `suspicious=1862`, actionable suspicious `266`.
  - After: actionable suspicious `250`.

- Structural checks:
  - `python3 tools/translate_hott/check_tex.py hlevels.tex zh/hlevels.tex --json-out zh/reports/hlevels.formula_fix.check.json`
  - `python3 tools/translate_hott/check_tex.py reals.tex zh/reals.tex --json-out zh/reports/reals.formula_fix.check.json`
  - Result for both modified chapters: `math_errors=[]`, `environment_errors=[]`, missing/extra refs/cites/labels all zero.
  - `ok=false` remains only because of existing bracket-scan warnings (`hlevels`: 28, `reals`: 54), consistent with known false positives.

- PDF build:
  - Command: `cd zh && TEXINPUTS=.:..: xelatex -halt-on-error -interaction=nonstopmode hott-online-zh.tex`
  - Result: exit 0, `Output written on hott-online-zh.pdf (374 pages)`.
