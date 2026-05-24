# HoTT Book 中文 AI 译稿

这是《Homotopy Type Theory: Univalent Foundations of Mathematics》（通常称为 The HoTT Book）的非官方中文 AI 辅助译稿。

当前版本定位为：**v1.0 AI 中文译稿**。

- 在线阅读/下载 PDF：[`zh/hott-online-zh.pdf`](zh/hott-online-zh.pdf)
- 中文 LaTeX 源文件：[`zh/`](zh/)
- 最终交付报告：[`zh/reports/final_delivery_report.md`](zh/reports/final_delivery_report.md)
- 最终术语表：[`zh/glossary-final.md`](zh/glossary-final.md)

## 重要说明

本仓库不是 HoTT Book 官方中文译本，也不是人工专家逐句审校后的出版定稿。

本译稿由 AI 辅助完成，并经过多轮自动化检查：

- 全书中文译稿已完成；
- PDF 可完整编译；
- 数学公式 diff 审计 `broken=0`；
- 全章节 LaTeX 数学环境、普通环境、label/ref/cref/cite 结构检查通过；
- 生成了最终术语表和交付报告。

仍建议读者在严肃引用、教学或研究使用前对关键段落自行核对英文原文。

## 仓库内容

为保持仓库轻量，本仓库只保留中文译稿及其编译所需的 LaTeX 支持文件，没有保留原书英文各章节源文件。

主要结构：

```text
zh/
  hott-online-zh.pdf        # 已编译的中文 PDF
  hott-online-zh.tex        # 中文版入口文件
  main-zh.tex               # 中文版主 LaTeX 文件
  *.tex                     # 中文章节译稿
  glossary-final.md         # 最终术语表
  reports/                  # 最终验证与交付报告
macros.tex                  # HoTT Book 原始宏定义，编译所需
references.bib              # 原书参考文献，编译所需
halpha.bst                  # 原书 bibliography style，编译所需
opt-*.tex                   # 原书版式选项，编译所需
```

## 编译方式

需要 XeLaTeX 和较完整的 TeX Live 环境。中文字体使用 Source Han Serif/Sans CN；若本地没有这些字体，需要安装思源宋体/思源黑体，或在 `zh/main-zh.tex` 中替换为本机可用中文字体。

推荐在仓库根目录运行：

```bash
make
```

这会依次运行 XeLaTeX、BibTeX、makeindex 和两轮 XeLaTeX。

如需手动编译，可参考：

```bash
cd zh
TEXINPUTS=.:..: xelatex -halt-on-error -interaction=nonstopmode hott-online-zh.tex
BIBINPUTS=..: BSTINPUTS=..: bibtex hott-online-zh
makeindex hott-online-zh.idx
TEXINPUTS=.:..: xelatex -halt-on-error -interaction=nonstopmode hott-online-zh.tex
TEXINPUTS=.:..: xelatex -halt-on-error -interaction=nonstopmode hott-online-zh.tex
```

## 当前验证状态

见 [`zh/reports/final_delivery_report.md`](zh/reports/final_delivery_report.md)。

摘要：

- PDF 页数：417
- 公式审计：`broken=0`
- 全章节结构检查：`math_errors=0`，`environment_errors=0`，引用/标签/cite 差异为 0
- 剩余问题主要是出版排版层面的 overfull/underfull box 与少量字体警告

## 原书与版权

原书项目：<https://github.com/HoTT/book>

原书 README 声明其采用 Creative Commons Attribution-ShareAlike 3.0 Unported License：
<http://creativecommons.org/licenses/by-sa/3.0/>

本中文译稿作为派生作品，同样按 CC BY-SA 3.0 共享。原书版权归原作者/Univalent Foundations Program 所有；本仓库仅提供非官方中文 AI 辅助译稿。

## 贡献

欢迎提交 issue 或 pull request 修正翻译、术语、排版和数学细节。尤其欢迎 HoTT/类型论/同伦论方向读者对关键数学段落进行人工审校。
