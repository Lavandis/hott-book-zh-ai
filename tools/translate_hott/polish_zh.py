#!/usr/bin/env python3
"""Conservative second-round polishing for zh/*.tex.

The script is intentionally rule-based.  It protects math, structural LaTeX
commands, and TikZ-like environments, then fixes common machine-translation
artifacts in the remaining prose.
"""

from __future__ import annotations

import argparse
import json
import re
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
ZH = ROOT / "zh"

CHAPTERS = [
    "reals",
    "hits",
    "preliminaries",
    "basics",
    "logic",
    "equivalences",
    "induction",
    "hlevels",
    "homotopy",
    "categories",
    "setmath",
    "formal",
    "introduction",
    "preface",
    "front",
    "blurb",
    "back",
]

PROTECTED_ENVS = {
    "tikzpicture",
    "xymatrix",
    "equation",
    "equation*",
    "align",
    "align*",
    "aligned",
    "gather",
    "gather*",
    "multline",
    "multline*",
    "narrowequation",
    "narrowequation*",
    "narrowmultline",
    "narrowmultline*",
}

PROTECTED_COMMANDS = {
    "label",
    "ref",
    "cref",
    "Cref",
    "autoref",
    "cite",
    "index",
    "indexdef",
    "indexsee",
    "symlabel",
    "begin",
    "end",
    "eqref",
    "pageref",
    "url",
    "href",
}

MATH_PATTERNS = [
    re.compile(r"(?<!\\)\$(?:\\.|[^$])*(?<!\\)\$"),
    re.compile(r"\\\[(?:.|\n)*?\\\]"),
]

COMMAND_WITH_ARG_RE = re.compile(
    r"\\(?:"
    + "|".join(re.escape(c) for c in sorted(PROTECTED_COMMANDS, key=len, reverse=True))
    + r")\*?(?:\[[^\[\]]*\])?\{[^{}]*\}"
)
COMMAND_RE = re.compile(r"\\[A-Za-z@]+|\\.")

WORD_REPLACEMENTS: list[tuple[str, str]] = [
    ("Th不是ation", "这个记号"),
    ("Th不是", "这不是"),
    ("Th是", "This"),
    ("th是", "this"),
    ("d是tingu是he", "distinguishe"),
    ("d是tingu是h", "distinguish"),
    ("d是tance", "distance"),
    ("d是ambiguates", "disambiguates"),
    ("d是ambiguate", "disambiguate"),
    ("div是ion", "division"),
    ("m是leading", "misleading"),
    ("m是sing", "missing"),
    ("ex是ting", "existing"),
    ("ex是t", "exist"),
    ("ar是e", "arise"),
    ("ra是e", "raise"),
    ("likew是e", "likewise"),
    ("otherw是e", "otherwise"),
    ("componentw是e", "componentwise"),
    ("prec是ely", "precisely"),
    ("surpr是ingly", "surprisingly"),
    ("surpr是ing", "surprising"),
    ("v是ualized", "visualized"),
    ("tw是ted", "twisted"),
    ("c是fully", "carefully"),
    ("transp或t", "transport"),
    ("f或mal", "formal"),
    ("f或mula", "formula"),
    ("f或mulate", "formulate"),
    ("f或ming", "forming"),
    ("f或m", "form"),
    ("f或ce", "force"),
    ("f或cing", "forcing"),
    ("f或tunately", "fortunately"),
    ("F或tunately", "Fortunately"),
    ("f或ward", "forward"),
    ("f或", "for"),
    ("w或th", "worth"),
    ("w或ry", "worry"),
    ("w或k", "work"),
    ("w或ld", "world"),
    ("m或ph是m", "morphism"),
    ("m或ph", "morph"),
    ("m或e", "more"),
    ("s或ted", "sorted"),
    ("s或t", "sort"),
    ("或dinary", "ordinary"),
    ("或dering", "ordering"),
    ("或der", "order"),
    ("或igin", "origin"),
    ("c或rect", "correct"),
    ("c或responding", "corresponding"),
    ("c或respond", "correspond"),
    ("c或ner", "corner"),
    ("n或th", "north"),
    ("the或etic", "theoretic"),
    ("the或y", "theory"),
    ("funct或ial", "functorial"),
    ("funct或", "functor"),
    ("recurs或", "recursor"),
    ("predecess或", "predecessor"),
    ("interi或", "interior"),
    ("behavi或", "behavior"),
    ("h且", "hand"),
    ("st且ard", "standard"),
    ("st且ing", "standing"),
    ("unf或tunate", "unfortunate"),
    ("analogou", "analogous"),
    ("seriou", "serious"),
    ("heterogeneou", "heterogeneous"),
    ("numerou", "numerous"),
    ("obviou", "obvious"),
    ("vacuou", "vacuous"),
    ("previou", "previous"),
    ("uniquenes", "uniqueness"),
    ("hypo这些s", "假设"),
    ("cons是ting", "consisting"),
    ("cons是t", "consist"),
    ("cons是tent", "consistent"),
    ("sat是fy", "satisfy"),
    ("sat是fie", "satisfie"),
    ("sat是fact或y", "satisfactory"),
    ("expresse", "express"),
    ("facilitate", "facilitates"),
    ("是一个lso", "也"),
    ("是一个utomatically", "自动"),
    ("是一个menable", "适合"),
    ("是一个ssociative", "满足结合律"),
    ("一个n ", "一个 "),
    ("homotopy type theory", "同伦类型论"),
    ("Homotopy Type Theory", "同伦类型论"),
    ("Homotopy type theory", "同伦类型论"),
    ("homotopy 类型论", "同伦类型论"),
    ("Homotopy 类型论", "同伦类型论"),
    ("univalent foundations", "单价基础"),
    ("type theory", "类型论"),
    ("Type theory", "类型论"),
    ("类型 theory", "类型论"),
    ("identity type", "恒等类型"),
    ("恒等 type", "恒等类型"),
    ("higher inductive type", "高阶归纳类型"),
    ("higher inductive types", "高阶归纳类型"),
    ("高阶 inductive 类型", "高阶归纳类型"),
    ("ordinary inductive type", "普通归纳类型"),
    ("ordinary inductive types", "普通归纳类型"),
    ("普通 inductive 类型", "普通归纳类型"),
    ("induction principle", "归纳原理"),
    ("recursion principle", "递归原理"),
    ("elimination rule", "消去规则"),
    ("elimination rules", "消去规则"),
    ("introduction rule", "引入规则"),
    ("introduction rules", "引入规则"),
    ("computation rule", "计算规则"),
    ("computation rules", "计算规则"),
    ("judgmental equality", "判断相等"),
    ("judgmental 相等", "判断相等"),
    ("propositional equality", "命题相等"),
    ("命题al 相等", "命题相等"),
    ("定义al 相等", "定义相等"),
    ("definition", "定义"),
    ("Definition", "定义"),
    ("theorem", "定理"),
    ("Theorem", "定理"),
    ("lemma", "引理"),
    ("Lemma", "引理"),
    ("proof assistant", "证明助理"),
    ("constructive mathematics", "构造性数学"),
    ("classical mathematics", "经典数学"),
    ("intuitionistic logic", "直觉主义逻辑"),
    ("excluded middle", "排中律"),
    ("axiom of choice", "选择公理"),
    ("function extensionality", "函数外延性"),
    ("univalence axiom", "单价性公理"),
    ("higher groupoid", "高阶群胚"),
    ("infinity-groupoid", "$\\infty$-群胚"),
    ("∞-groupoid", "$\\infty$-群胚"),
    ("higher 路径", "高阶路径"),
    ("路径 构造子", "路径构造子"),
    ("点 构造子", "点构造子"),
    ("point constructor", "点构造子"),
    ("path constructor", "路径构造子"),
    ("path constructors", "路径构造子"),
    ("点ed", "带点"),
    ("pointed", "带点"),
    ("base point", "基点"),
    ("view点", "观点"),
    ("点 to", "点要"),
    ("counter例", "反例"),
    ("counter例s", "反例"),
    ("例s", "例子"),
    ("证明s", "证明"),
    ("维度s", "维度"),
    ("构造子s", "构造子"),
    ("路径s", "路径"),
    ("函数s", "函数"),
    ("类型s", "类型"),
    ("元素s", "元素"),
    ("公理s", "公理"),
    ("定义s", "定义"),
    ("运算s", "运算"),
    ("宇宙s", "宇宙"),
    ("对象s", "对象"),
    ("关系s", "关系"),
    ("复形es", "复形"),
    ("free generation", "自由生成"),
    ("freely generated", "自由生成"),
    ("free 生成", "自由生成"),
    ("free 代数的", "自由代数"),
    ("代数的 theories", "代数理论"),
    ("代数的 结构", "代数结构"),
    ("代数的 topology", "代数拓扑"),
    ("范畴论的", "范畴论的"),
    ("拓扑的ly", "拓扑地"),
    ("拓扑的 区间", "拓扑区间"),
    ("经典的ly", "经典地"),
    ("构造性的ly", "构造性地"),
    ("命题ally", "在命题意义下"),
    ("定义ally", "按定义"),
    ("无限ly", "无限地"),
    ("严格正ly", "严格正地"),
    ("trans有限", "超限"),
    ("de有限ly", "肯定"),
    ("有限ly", "有限地"),
    ("极限ed", "受限"),
    ("极限ations", "限制"),
    ("re被覆盖", "恢复"),
    ("re覆盖", "恢复"),
    ("全都owed", "允许"),
    ("集合zer", "Setzer"),
    ("sub集合", "子集"),
    ("sub集合s", "子集"),
    ("集合oid", "setoid"),
    ("pre复合", "预复合"),
    ("传输ing", "传输"),
    ("ad接合ing", "添加"),
    ("ad接合t", "伴随"),
    ("dis接合t", "不交"),
    ("No其中", "其中没有任何地方"),
    ("定义d", "定义了"),
    ("构造ed", "构造了"),
    ("得到ed", "得到了"),
    ("Decl是", "宣布"),
    ("hypothes是", "假设"),
    ("hypothes是re", "假设是"),
    ("hypothes是一个", "假设总是"),
    ("analys是一个d", "分析为"),
    ("是refore", "因此"),
    ("作为re", "如前"),
    ("为long", "属于"),
    ("为ing", "作为"),
    ("一个dmissible", "可容许"),
    ("作为一个bove", "如上"),
    ("作为一个ttained", "达到"),
    ("作为一个ttested", "表明"),
    ("作为一个nalogous", "类似于"),
    ("是一个dmittedly", "诚然"),
    ("是一个lways", "总是"),
    ("是一个pplied", "应用于"),
    ("是一个 simple", "是一个简单的"),
    ("是一个 sort", "是一种"),
    ("是一个ll", "全都"),
    ("加法al", "附加的"),
    ("加法 为", "除了"),
    ("this 定义", "这个定义"),
    ("This 定义", "这个定义"),
    ("the 定义", "该定义"),
    ("The 定义", "该定义"),
    ("this 证明", "这个证明"),
    ("the 证明", "该证明"),
    ("this 引理", "这个引理"),
    ("the 引理", "该引理"),
    ("this 定理", "这个定理"),
    ("the 定理", "该定理"),
    ("this 章", "本章"),
    ("this section", "本节"),
    ("this 节", "本节"),
    ("this book", "本书"),
    ("this 本书", "本书"),
    ("this type", "这个类型"),
    ("this 类型", "这个类型"),
    ("that 类型", "那个类型"),
    ("a type", "一个类型"),
    ("a 类型", "一个类型"),
    ("any type", "任意类型"),
    ("any 类型", "任意类型"),
    ("every type", "每个类型"),
    ("each type", "每个类型"),
    ("a 函数", "一个函数"),
    ("a 映射", "一个映射"),
    ("a 点", "一个点"),
    ("a 路径", "一条路径"),
    ("a 证明", "一个证明"),
    ("a 构造子", "一个构造子"),
    ("an 元素", "一个元素"),
    ("an 运算", "一个运算"),
    ("an 归纳类型", "一个归纳类型"),
    ("a 高阶归纳类型", "一个高阶归纳类型"),
    ("the 函数", "该函数"),
    ("the 映射", "该映射"),
    ("the 类型", "该类型"),
    ("the 路径", "该路径"),
    ("the 构造子", "该构造子"),
    ("the 计算规则", "这些计算规则"),
    ("with a", "带有一个"),
    ("with the", "带有该"),
    ("with 基点", "以基点"),
    ("with 常数", "以常数"),
    ("with 余定义域", "以余定义域"),
    ("for every", "对每个"),
    ("for each", "对每个"),
    ("for all", "对所有"),
    ("for any", "对任意"),
    ("whereas", "而"),
    ("其中as", "而"),
    ("由于 that", "因为这"),
    ("Moreover", "此外"),
    ("Moreover,", "此外，"),
    ("Furthermore", "此外"),
    ("Furthermore,", "此外，"),
    ("Conversely", "反过来"),
    ("Similarly", "类似地"),
    ("similarly", "类似地"),
    ("Finally", "最后"),
    ("终末ly", "最后"),
    ("终末", "终末"),
    ("First", "首先"),
    ("Secondly", "其次"),
    ("Third", "第三"),
    ("Fourth", "第四"),
    ("例如,", "例如，"),
    ("特别地,", "特别地，"),
    ("因此,", "因此，"),
    ("然而,", "然而，"),
    ("此外,", "此外，"),
    ("另一方面,", "另一方面，"),
    ("换言之,", "换言之，"),
    ("当然,", "当然，"),
    ("注意 ", "注意，"),
    ("回忆 ", "回忆，"),
    ("As 注ed", "如前所述"),
    ("as 注ed", "如前所述"),
    ("As noted", "如前所述"),
    ("as noted", "如前所述"),
    ("As in", "如同"),
    ("as in", "如同"),
    ("Recall in", "回忆"),
    ("Recall", "回忆"),
    ("We now", "现在我们"),
    ("we now", "现在我们"),
    ("We first", "我们首先"),
    ("we first", "我们首先"),
    ("We also", "我们也"),
    ("we also", "我们也"),
    ("We have", "我们有"),
    ("we have", "我们有"),
    ("We can", "我们可以"),
    ("we can", "我们可以"),
    ("We will", "我们将"),
    ("we will", "我们将"),
    ("We may", "我们可以"),
    ("we may", "我们可以"),
    ("we do", "我们"),
    ("we saw", "我们看到"),
    ("we expect", "我们期望"),
    ("we define", "我们定义"),
    ("we obtain", "我们得到"),
    ("we need", "我们需要"),
    ("we must", "我们必须"),
    ("we want", "我们想要"),
    ("we prove", "我们证明"),
    ("we show", "我们说明"),
    ("我 们", "我们"),
    ("我们可以 use", "我们可以使用"),
    ("我们可以 consider", "我们可以考虑"),
    ("我们可以 show", "我们可以说明"),
    ("我们可以 define", "我们可以定义"),
    ("我们可以 assume", "我们可以假设"),
    ("我们有 to", "我们必须"),
    ("我们将 see", "我们将看到"),
    ("我们将 rely", "我们将依赖"),
    ("我们将 refer", "我们将称"),
    ("我们将 use", "我们将使用"),
    ("我们将 show", "我们将说明"),
    ("我们有 seen", "我们已经看到"),
    ("我们有 already", "我们已经"),
    ("存在 a", "存在一个"),
    ("存在 an", "存在一个"),
    ("存在 no", "不存在"),
    ("存在 little", "几乎没有"),
    ("存在 two", "存在两个"),
    ("给定 any", "给定任意"),
    ("给定 a", "给定一个"),
    ("给定 an", "给定一个"),
    ("使得 ", "使得 "),
    ("其 是", "它是"),
    ("其 可以", "它可以"),
    ("其 中", "其中"),
    ("照常", "照常"),
    ("平凡", "平凡的"),
    ("非平凡 ", "非平凡的 "),
    ("典范的", "典范"),
    ("自然数", "自然数"),
    ("映射 the", "映射该"),
    ("source", "源"),
    ("target", "目标"),
    ("源 of", "来源"),
    ("slogan", "口号"),
    ("computer implementations", "计算机实现"),
    ("black boxes", "黑箱"),
    ("well-known", "众所周知的"),
    ("standard set-theoretic", "标准集合论"),
    ("elementary topos theory", "初等等价理论"),
    ("topos theory", "topos 理论"),
]

REGEX_REPLACEMENTS: list[tuple[re.Pattern[str], str]] = [
    (re.compile(r"\bTh不是\b"), "这不是"),
    (re.compile(r"\bIt 称为\b"), "它称为"),
    (re.compile(r"\bIt is generated by\b"), "它由如下构造子生成"),
    (re.compile(r"\bIt (称为|是)\b"), r"它\1"),
    (re.compile(r"\bThis is\b"), "这就是"),
    (re.compile(r"\bThis means\b"), "这意味着"),
    (re.compile(r"\bThis choice\b"), "这个选择"),
    (re.compile(r"\bThe (.+?) says that\b"), r"\1说明"),
    (re.compile(r"\ba ([\u4e00-\u9fff])"), r"一个\1"),
    (re.compile(r"\ban ([\u4e00-\u9fff])"), r"一个\1"),
    (re.compile(r"\bthe ([\u4e00-\u9fff])"), r"该\1"),
    (re.compile(r"\bthis ([\u4e00-\u9fff])"), r"这个\1"),
    (re.compile(r"\bthat ([\u4e00-\u9fff])"), r"那个\1"),
    (re.compile(r"\bany ([\u4e00-\u9fff])"), r"任意\1"),
    (re.compile(r"\bevery ([\u4e00-\u9fff])"), r"每个\1"),
    (re.compile(r"\beach ([\u4e00-\u9fff])"), r"每个\1"),
    (re.compile(r"\bwith ([\u4e00-\u9fff])"), r"带有\1"),
    (re.compile(r"\bfor ([\u4e00-\u9fff])"), r"对\1"),
    (re.compile(r"\bof ([\u4e00-\u9fff])"), r"的\1"),
    (re.compile(r"\bin ([\u4e00-\u9fff])"), r"在\1"),
    (re.compile(r"\bto ([\u4e00-\u9fff])"), r"到\1"),
    (re.compile(r"([\u4e00-\u9fff]) of\b"), r"\1的"),
    (re.compile(r"([\u4e00-\u9fff]) with\b"), r"\1带有"),
    (re.compile(r"([\u4e00-\u9fff]) and ([\u4e00-\u9fff])"), r"\1且\2"),
    (re.compile(r"([\u4e00-\u9fff]) or ([\u4e00-\u9fff])"), r"\1或\2"),
    (re.compile(r"([\u4e00-\u9fff]) is ([\u4e00-\u9fff])"), r"\1是\2"),
    (re.compile(r"([\u4e00-\u9fff]) are ([\u4e00-\u9fff])"), r"\1是\2"),
    (re.compile(r"([\u4e00-\u9fff]) can be ([\u4e00-\u9fff])"), r"\1可以被\2"),
    (re.compile(r"([\u4e00-\u9fff]) has ([\u4e00-\u9fff])"), r"\1有\2"),
    (re.compile(r"([\u4e00-\u9fff]) have ([\u4e00-\u9fff])"), r"\1有\2"),
    (re.compile(r" +([，。；：！？、])"), r"\1"),
    (re.compile(r"([（(]) +"), r"\1"),
    (re.compile(r" +([）)])"), r"\1"),
    (re.compile(r"([\u4e00-\u9fff]) +([\u4e00-\u9fff])"), r"\1\2"),
    (re.compile(r"，\s*"), "，"),
    (re.compile(r"。\s*"), "。"),
]


def protect(text: str) -> tuple[str, list[str]]:
    protected: list[str] = []

    def repl(match: re.Match[str]) -> str:
        protected.append(match.group(0))
        return f"@@P{len(protected) - 1}@@"

    for pattern in MATH_PATTERNS:
        text = pattern.sub(repl, text)
    text = COMMAND_WITH_ARG_RE.sub(repl, text)
    text = COMMAND_RE.sub(repl, text)
    return text, protected


def unprotect(text: str, protected: list[str]) -> str:
    for index, value in reversed(list(enumerate(protected))):
        text = text.replace(f"@@P{index}@@", value)
    return text


def polish_segment(text: str) -> str:
    placeholders: list[str] = []

    def keep(match: re.Match[str]) -> str:
        placeholders.append(match.group(0))
        return f"@@K{len(placeholders) - 1}@@"

    text = re.sub(r"@@P\d+@@", keep, text)

    for old, new in WORD_REPLACEMENTS:
        text = text.replace(old, new)
    for pattern, new in REGEX_REPLACEMENTS:
        text = pattern.sub(new, text)

    for index, value in enumerate(placeholders):
        text = text.replace(f"@@K{index}@@", value)
    return text


def polish_line(line: str, active_envs: list[str]) -> tuple[str, list[str]]:
    begin_envs = re.findall(r"\\begin\{([^{}]+)\}", line)
    end_envs = re.findall(r"\\end\{([^{}]+)\}", line)
    protected_now = bool(active_envs) or any(env in PROTECTED_ENVS for env in begin_envs)

    out = line
    if not protected_now and not line.lstrip().startswith("%"):
        body, protected = protect(line)
        out = unprotect(polish_segment(body), protected)

    for env in begin_envs:
        if env in PROTECTED_ENVS:
            active_envs.append(env)
    for env in end_envs:
        if env in PROTECTED_ENVS and env in active_envs:
            active_envs.pop(len(active_envs) - 1 - active_envs[::-1].index(env))
    return out, active_envs


def polish_text(text: str) -> str:
    active_envs: list[str] = []
    lines = []
    for line in text.splitlines(keepends=True):
        out, active_envs = polish_line(line, active_envs)
        lines.append(out)
    return "".join(lines)


def suspicious_count(text: str) -> int:
    patterns = [
        r"[\u4e00-\u9fff][A-Za-z]{2,}",
        r"[A-Za-z]{2,}[\u4e00-\u9fff]",
        r"Th不是",
        r"一个dmissible",
        r"定义d",
        r"circle盘",
        r"de有限",
        r"拓扑的ly",
        r"\b(the|The|this|This|that|That|is|are|of|and|or|for|with|from|we|We|have|has)\b",
    ]
    return sum(len(re.findall(pattern, text)) for pattern in patterns)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("chapters", nargs="*", default=CHAPTERS)
    parser.add_argument("--manifest", type=Path, default=ZH / "reports" / "polish_manifest.json")
    args = parser.parse_args()

    args.manifest.parent.mkdir(parents=True, exist_ok=True)
    records = []
    for chapter in args.chapters:
        name = chapter.removesuffix(".tex")
        path = ZH / f"{name}.tex"
        before = path.read_text(encoding="utf-8")
        after = polish_text(before)
        if after != before:
            path.write_text(after, encoding="utf-8")
        records.append(
            {
                "chapter": name,
                "path": str(path.relative_to(ROOT)),
                "changed": after != before,
                "bytes_before": len(before.encode("utf-8")),
                "bytes_after": len(after.encode("utf-8")),
                "suspicious_before": suspicious_count(before),
                "suspicious_after": suspicious_count(after),
            }
        )
        print(
            f"{name}: changed={after != before} "
            f"suspicious {records[-1]['suspicious_before']} -> {records[-1]['suspicious_after']}"
        )

    manifest = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "chapters": records,
    }
    args.manifest.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
