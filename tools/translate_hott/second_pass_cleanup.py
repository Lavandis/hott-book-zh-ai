#!/usr/bin/env python3
"""Second-pass cleanup for the generated Chinese HoTT translation.

The first pass for reals.tex was a deterministic word replacement fallback.
This script keeps LaTeX structure conservative while removing the most visible
dictionary artifacts and restoring math/TikZ material from the English source.
"""

from __future__ import annotations

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
ZH = ROOT / "zh"

MATH_ENVS = {
    "equation",
    "equation*",
    "align",
    "align*",
    "aligned",
    "multline",
    "multline*",
    "narrowmultline",
    "narrowmultline*",
    "narrowequation",
    "narrowequation*",
    "gather",
    "gather*",
    "tikzpicture",
    "xymatrix",
}

INLINE_MATH_RE = re.compile(r"(?<!\\)\$(?:\\.|[^$])*(?<!\\)\$")
DISPLAY_MATH_RE = re.compile(r"\\\[(.*?)\\\]", re.DOTALL)
BEGIN_RE = re.compile(r"\\begin\{([^{}]+)\}")
END_RE = re.compile(r"\\end\{([^{}]+)\}")


def replace_inline_math_from_source(src: str, dst: str) -> str:
    src_inline = INLINE_MATH_RE.findall(src)
    dst_inline = INLINE_MATH_RE.findall(dst)
    if len(src_inline) == len(dst_inline):
        iterator = iter(src_inline)
        dst = INLINE_MATH_RE.sub(lambda _m: next(iterator), dst)

    src_display = DISPLAY_MATH_RE.findall(src)
    dst_display = DISPLAY_MATH_RE.findall(dst)
    if len(src_display) == len(dst_display):
        iterator = iter(src_display)
        dst = DISPLAY_MATH_RE.sub(lambda _m: r"\[" + next(iterator) + r"\]", dst)
    return dst


def restore_math_environment_lines(src_text: str, dst_text: str) -> str:
    src_lines = src_text.splitlines(keepends=True)
    dst_lines = dst_text.splitlines(keepends=True)
    if len(src_lines) != len(dst_lines):
        return dst_text

    out: list[str] = []
    active: list[str] = []
    for src, dst in zip(src_lines, dst_lines):
        begins = [m.group(1) for m in BEGIN_RE.finditer(src)]
        ends = [m.group(1) for m in END_RE.finditer(src)]
        line_is_math = bool(active) or any(env in MATH_ENVS for env in begins)
        out.append(src if line_is_math else dst)

        for env in begins:
            if env in MATH_ENVS:
                active.append(env)
        for env in ends:
            if env in MATH_ENVS and env in active:
                active.pop(len(active) - 1 - active[::-1].index(env))
    return "".join(out)


def cleanup_hits() -> None:
    path = ZH / "hits.tex"
    text = path.read_text(encoding="utf-8")
    replacements = {
        "circle和球面": "圆与球面",
        "2-circle盘": "二维圆盘",
        "circle盘ussed": "讨论了",
        "圆盘ussed": "讨论了",
        "circle盘ussion": "讨论",
        "圆盘ussion": "讨论",
        "circle盘uss": "讨论",
        "圆盘uss": "讨论",
        "circle盘": "圆盘",
    }
    for old, new in replacements.items():
        text = text.replace(old, new)
    path.write_text(text, encoding="utf-8")


def normalize_reals_prose(text: str) -> str:
    replacements: list[tuple[str, str]] = [
        ("任意 基础 的 数学 配得上 的 其 名称 必须 最终 处理  构造 的 实数 作为 理解 由 mathematical 分析, 即 作为一个 完备 阿基米德有序域.",
         "任何名副其实的数学基础，最终都必须处理实数的构造，并把它们理解为数学分析中的对象，也就是完备的阿基米德有序域。"),
        ("存在 两个 概念 的 完备ness.", "完备性有两种概念。"),
        ("一个 由 Cauchy 需要 这  实数 是 闭合 在...下 极限 的 Cauchy 列", "Cauchy 意义下的完备要求实数对 Cauchy 列的极限封闭"),
        ("而  更强 一个 由 Dedekind 需要 闭合 在...下 Dedekind 分割.", "而更强的 Dedekind 完备性要求对 Dedekind 分割封闭。"),
        ("这些 导致 到 两个 方式 的 构造 实数, 其 我们 研究 在", "这给出两种构造实数的方式，我们分别在"),
        ("且 \\cref{sec:cauchy-reals}, 分别.", "和 \\cref{sec:cauchy-reals} 中研究它们。"),
        ("我们 刻画  两个 构造 在 项 的 泛性质", "我们用泛性质刻画这两种构造"),
        ("Dedekind 实数 是 终末 阿基米德有序域, 且  Cauchy 实数  初始 Cauchy 完备 阿基米德有序域.",
         "Dedekind 实数是终末阿基米德有序域，而 Cauchy 实数是初始 Cauchy 完备阿基米德有序域。"),
        ("在 传统 构造性数学,", "在传统构造性数学中，"),
        ("实数 always 似乎 到 需要 certain 妥协.", "实数的构造似乎总要作出某种妥协。"),
        ("Dedekind 实数 工作 better 带有 幂集 或 某些 其他 form 的 impredicativity", "Dedekind 实数在有幂集或某种非谓词性原则时更容易处理"),
        ("而 Cauchy 实数 工作 良好 在  presence 的 可数选择.", "而 Cauchy 实数在有可数选择时表现良好。"),
        ("然而, 我们 给出 一个 新 构造 的  Cauchy 实数 作为一个 高阶归纳-归纳类型 这 似乎 为 一个 第三 可能性, 其 需要 既不 幂集 也不 可数选择.",
         "然而，我们给出一种新的 Cauchy 实数构造，把它们作为高阶归纳-归纳类型；这似乎提供了第三种可能性，既不需要幂集，也不需要可数选择。"),
        ("我们 comp是 两个 构造 的 实数.", "我们比较这两种实数构造。"),
        ("Cauchy 实数 是 包含 在  Dedekind 实数.", "Cauchy 实数包含在 Dedekind 实数中。"),
        ("它们 重合 若 排中律 或 可数选择 成立, 但 在 一般  包含 可能 是 真.",
         "若排中律或可数选择成立，二者重合；但一般而言，这个包含可能是真包含。"),
        ("我们 考虑 三个 概念 的 紧致性 的  闭区间", "我们考察闭区间"),
        ("我们首先 说明 这", "我们首先说明"),
        ("在  sense 这", "其含义是"),
        ("在 相反,", "相反，"),
        ("性质 这 每个 列 h作为一个 收敛子列", "性质，即每个列都有收敛子列，"),
        ("其 是一个 instance 的 排中律.", "这是排中律的一个实例。"),
        ("终末ly, 我们 discuss", "最后，我们讨论"),
        ("紧致ness", "紧致性"),
        ("一个 朴素 表述 的  有限子覆盖 性质 做 不 工作, 但 一个 证明 相关 概念 的 归纳覆盖s 做.",
         "有限子覆盖性质的朴素表述并不好用，但一个与证明相关的归纳覆盖概念可以工作。"),
        ("这 section 是 基本上 标准 构造性分析.", "本节基本上是标准的构造性分析。"),
        ("发展 的 实数 且 分析 在 同伦类型论 可以被 easily made 兼容 带有 经典数学.",
         "同伦类型论中的实数和分析可以很容易地与经典数学兼容。"),
        ("由 假设 排中律 且  选择公理 我们得到 标准 经典分析", "假设排中律和选择公理后，我们得到标准的经典分析"),
        ("foundational questions 关于  impredicative nature 的  Dedekind 实数 消失",
         "关于 Dedekind 实数非谓词性本质的基础问题也随之消失"),
        ("且  区间 是一个s 紧致 作为 它 可以被.", "而区间也以所有应有的方式成为紧致的。"),
        ("我们 close  章 由 构造 Conway's 超实数 作为一个 高阶归纳-归纳类型 在",
         "本章最后，我们在"),
        (";\\n 构造 是 更多 自然 在 univalent 类型论 比 在  经典 集合 theory.",
         " 中把 Conway 的超实数构造为高阶归纳-归纳类型；这个构造在单价类型论中比在经典集合论中更自然。"),
        ("在 加法 到", "除了"),
        ("基本 theory", "基本理论"),
        ("作为 noted above", "如上所述"),
        ("我们使用 ``高阶归纳-归纳类型s'' 对", "我们对"),
        ("且  超实数", "和超实数"),
        ("这些 结合  ideas 的", "使用“高阶归纳-归纳类型”；它们把"),
        ("带有  概念 的 归纳-归纳类型 提到 在", "中的思想同 \\cref{sec:generalizations} 提到的归纳-归纳类型概念结合起来"),
        ("我们将 也 经常 使用", "我们也会经常使用"),
        ("传统 逻辑 记号 描述 在", "在"),
        ("且  事实 (证明 在", "中描述的传统逻辑记号，以及在"),
        ("这 我们的 ``集合'' 是有如下 方式 我们会 expect.", "中证明的事实：我们的“集合”具有预期的行为。"),
        ("Note 这", "注意，"),
        ("total 空间 的  universal 覆盖 的  circle", "圆的万有覆盖的全空间"),
        ("经典 algebraic 拓扑", "经典代数拓扑"),
        ("类型 是 contractible", "这个类型是可缩的"),
        ("于是 equivalent 到  singleton 类型", "因而等价于单点类型"),
        ("所以 它 cannot 是 配备\\n带有 一个 non-trivial 代数结构.", "所以不能配备非平凡的代数结构。"),
        ("我们首先 构造  有理数", "我们首先构造有理数"),
        ("作为 实数 可以 则 是 seen 作为一个 完备化\\n的", "因为实数随后可看作"),
        ("一个 专家 将 点 出 这", "专家会指出，"),
        ("可以被 replaced 由 任意 近似 域", "可以替换为任意近似域"),
        ("i.e., 一个 子环 的", "即"),
        ("在 其 任意 精确 近似 inverses", "的一个子环，其中可以任意精确地近似逆元"),
        ("exist.", "。"),
        ("一个 例子 是\\n环 的 二进有理数", "一个例子是二进有理数环"),
        ("其 是 那些 的  form", "也就是形如"),
        ("若 我们 were implementing 构造性数学 在 一个 computer", "如果我们在计算机中实现构造性数学"),
        ("一个 近似 域 会是 更多 合适", "近似域会更合适"),
        ("但 我们 留给 such finesse 对 那些\\nwho care 关于  数字 的~$\\pi$.",
         "但这种精细处理留给关心~$\\pi$ 的数字的人。"),
        ("我们构造ed", "我们构造了"),
        ("and observed that this quotient is generated by an idempotent.", "并观察到这个商由一个幂等元生成。"),
        ("我们 saw 这", "我们已经看到"),
        ("free 交换环", "自由交换环"),
        ("构造 沿着  相同 思路 也", "也沿着同样的思路构造"),
        ("即 作为 商", "即作为商"),
        ("其中\\n", "其中\n"),
        ("换句话说", "换句话说"),
        ("那里 可以被\\n无 除法 由 零 因为 我们 巧妙地 added 一个 到  分母", "不会出现除以零，因为我们巧妙地给分母加了 $1$"),
        ("Here too 我们\\n有 一个 典范 choice 的 代表元", "这里同样有代表元的典范选择"),
        ("即 分数 在 最低 项", "即最简分数"),
        ("于是 我们可以\\n应用", "于是我们可以应用"),
        ("到 得到 一个 集合", "得到集合"),
        ("其\\n再次 h作为一个 可判定 相等", "它同样具有可判定相等"),
        ("我们做 不 费心 到 写作 down", "我们不费心写出"),
        ("作为 我们 相信 这 我们的 读者\\nknow how 到 compute 带有 分数", "因为我们相信读者知道如何计算分数"),
        ("甚至 在  情形 当 一个 是一个dded 到  分母", "即使分母中加了 $1$ 也是如此"),
        ("让我们 只是 记录  结论 这 存在 一个 完全 无问题 构造 的\\n 有序域 的 有理数", "我们只记录结论：有理数的有序域可以完全无问题地构造出来"),
        ("带有 一个 可判定 相等 且 可判定 序", "并且具有可判定相等和可判定序"),
        ("它 可以 也 是 characterized 作为 初始 有序域", "它也可以刻画为初始有序域"),
        ("终末ly", "最后"),
        ("我们将 记作 由", "我们记"),
        ("类型 的 正有理数", "为正有理数类型"),
        ("让我们首先 回顾  基本 思想 的 Dedekind's 构造.", "让我们首先回顾 Dedekind 构造的基本思想。"),
        ("我们使用 two-sided Dedekind\\n分割", "我们使用双侧 Dedekind 分割"),
        ("作为 相对 到 一个 often used one-sided 版本", "而不是常用的单侧版本"),
        ("因为  对称性 makes\\n构造 更多 优雅", "因为对称性使构造更优雅"),
        ("且 它 起作用 构造地 也 作为 经典地", "并且它在构造性和经典意义下都可行"),
        ("一个 \\emph{Dedekind 分割}", "一个 \\emph{Dedekind 分割}"),
        ("consists 的 一个 pair", "由一对"),
        ("的 sub集合", "子集"),
        ("称为 \\n\\emph{下} 且 \\emph{上分割} 分别", "组成，分别称为\\emph{下分割}和\\emph{上分割}"),
        ("有居留", "有居留"),
        ("圆整", "圆整"),
        ("不交", "不交"),
        ("定位", "定位"),
        ("读作  圆整ness 条件 从 左 到 右 tells 我们 这 分割 是 \\emph{open}", "圆整性条件从左到右读，说明分割是\\emph{开}的"),
        ("且 从 右 到 左 这 它们 是 \\emph{下}, 分别 \\emph{上}, 集合.", "从右到左读，说明它们分别是\\emph{下}集合和\\emph{上}集合。"),
        ("定位性 条件 陈述 这 存在 无 大 间隙 之间 $L$ 且 $U$.", "定位性条件说明 $L$ 与 $U$ 之间没有大的间隙。"),
        ("因为 分割\\n是 always open, 它们 never 包含  ``点 在 between'', 甚至 当 它 是 有理.",
         "由于分割总是开的，它们从不包含“中间的点”，即便这个点是有理数也是如此。"),
        ("一个\\n典型 Dedekind 分割 看起来 像 这", "一个典型的 Dedekind 分割如下所示"),
        ("我们或许 naively 翻译", "我们或许会朴素地把"),
        ("非形式 定义 到 类型论 由 saying 这", "非形式定义翻译到类型论中，说"),
        ("是一个 pair 的 映射", "是一对映射"),
        ("但 我们 saw 在", "但我们在"),
        ("歧义", "歧义"),
        ("Once 我们", "一旦我们"),
        ("使用 一个 特定", "使用某个特定的"),
        ("到 定义 分割", "来定义分割"),
        ("类型 的 实数 将 reside 在  next\\n宇宙", "实数类型就会位于下一个宇宙"),
        ("在 原理 我们应当 是 able 到 keep track 的", "原则上我们应当能够跟踪"),
        ("especially 带有  help 的 一个 证明助理", "特别是在证明助理的帮助下"),
        ("但 doing 所以 here 会\\n只是 burden 我们 带有 繁琐事务 这 我们 prefer 到 避免", "但在这里这样做只会带来我们希望避免的繁琐事务"),
        ("我们将 因此 使 一个\\nsimplifying 假设 这", "因此我们作一个简化假设："),
        ("是 sufficient 对所有\\n我们的 purposes", "足以满足我们的所有目的"),
        ("事实上", "事实上"),
        ("构造 的  Dedekind 实数 是 quite 稳健 到 逻辑\\n操作", "Dedekind 实数的构造对逻辑操作相当稳健"),
        ("存在 several 方式 在 其 我们可以 使 sense 的 使用 一个 single 类型", "有几种方式可以理解使用单一类型"),
        ("我们 可以 identify", "我们可以把"),
        ("带有  歧义", "同歧义记号"),
        ("且 track 所有  宇宙s\\n  这 appear 在 定义 且 构造", "等同起来，并跟踪定义和构造中出现的所有宇宙"),
        ("我们 可以 假设", "我们可以假设"),
        ("其 本质上 collapses", "它本质上把"),
        ("到 \\n  最低 层级", "塌缩到最低层级"),
        ("其 我们称", "我们称之为"),
        ("一个 经典 mathematician who 不是 interested 在", "一个不关心"),
        ("intricacies 的 type-theoretic\\n  宇宙s 或 computation", "类型论宇宙或计算细节的经典数学家"),
        ("可以 simply 假设", "可以直接假设"),
        ("Th不是 只 eradicates questions 关于", "这不仅消除了关于"),
        ("但 也 转为 everything 我们做 到  标准 经典", "也把我们所做的一切化为标准的经典"),
        ("构造 的 实数", "实数构造"),
        ("在  其他 end 的  spectrum", "在谱系的另一端"),
        ("一个 可能 ask 对 一个 minimal requirement 这 makes\\n   构造 工作.",
         "人们也可以追问使构造成立的最小要求。"),
        ("expressible 使用 只 conjunctions, disjunctions, 且 existential quantifiers", "只用合取、析取和存在量词就可表达"),
        ("在...上", "在"),
        ("其\\n  是一个 countable 集合", "而 \\Q 是可数集合"),
        ("于是 我们 可以 取", "于是我们可以取"),
        ("为  初始", "为初始"),
        ("一个 格", "一个格"),
        ("带有 countable joins", "带有可数并"),
        ("在 其 binary meets distribute", "且其中二元交分配于"),
        ("这\\n  会 导致 到 一个 构造 的", "这会导致把"),
        ("作为一个 高阶归纳-归纳类型", "构造为高阶归纳-归纳类型"),
        ("但 一个\\n  experiment 的 这 kind", "不过这种实验"),
        ("是 enough", "已经足够"),
        ("在 所有  above 情形", "在以上所有情形中"),
        ("不再赘述", "不再赘述"),
        ("我们 翻译  非形式 定义 到 类型论", "我们把非形式定义翻译到类型论中"),
        ("Throughout 这 章", "在本章中"),
        ("逻辑 记号 从", "来自"),
        ("是一个 pair", "是一对"),
        ("mere 谓词", "纯谓词"),
        ("which is", "满足"),
        ("对所有", "对所有"),
        ("我们 let", "我们令"),
        ("记作  conjunction 的 这些 条件", "表示这些条件的合取"),
        ("类型 的\\n  \\define{Dedekind 实数} 是", "\\define{Dedekind 实数}类型为"),
        ("它 是一个pparent", "显然"),
        ("是一个 纯命题", "是纯命题"),
        ("形成集合 too", "也形成集合"),
        ("对 variants 的", "关于"),
        ("其 导致 到", "的变体，它们分别给出"),
        ("扩展实数, 下 且 上实数, 且  区间\\n定义域", "扩展实数、下实数和上实数以及区间域"),
        ("存在 一个 嵌入", "有一个嵌入"),
        ("其 associates 带有 each 有理", "它把每个有理数"),
        ("我们将 simply 写作", "我们将简写"),
        ("对  分割", "表示分割"),
        ("associated 带有 一个 有理数", "对应的有理数"),
    ]

    for old, new in replacements:
        text = text.replace(old, new)

    regex_replacements = [
        (r"\bh作为一个\b", "有一个"),
        (r"\b作为一个\b", "作为一个"),
        (r"\b是一个dmissible\b", "是 admissible"),
        (r"\b一个dmissible\b", "admissible"),
        (r"是一个rchimedean", "是阿基米德的"),
        (r"\b一个rchimedean\b", "阿基米德"),
        (r"archi\\-me\\-de\\-一个", r"archi\\-me\\-dean"),
        (r"一个nalogous", "类似"),
        (r"一个gain", "再次"),
        (r"一个lready", "已经"),
        (r"一个lso", "也"),
        (r"一个utomatic", "自动"),
        (r"一个pplicable", "可应用"),
        (r"一个pparent", "显然"),
        (r"Th不是", "这不"),
        (r"th不是ation", "这个记号"),
        (r"th是一个llows", "这允许"),
        (r"th是一个ssumption", "这个假设"),
        (r"al从而", "也"),
        (r"lim显然ly", "显然以"),
        (r"终末ly", "最后"),
        (r"完备ness", "完备性"),
        (r"不交ness", "不交性"),
        (r"有界ness", "有界性"),
        (r"圆整ness", "圆整性"),
        (r"separatedness", "分离性"),
        (r"formul作为一个re related", "这些公式与"),
        (r"收敛nce", "收敛"),
        (r"集合ting", "背景"),
        (r"定义d", "定义"),
        (r"满足ing", "满足"),
        (r"由 taking", "通过取"),
        (r"由 means 的", "借助"),
        (r"带有", "带有"),
        (r"且", "且"),
        (r" +", " "),
        (r" ([，。：；、])", r"\1"),
        (r"([（]) ", r"\1"),
        (r" ([）])", r"\1"),
    ]
    for pattern, repl in regex_replacements:
        text = re.sub(pattern, repl, text)

    return text


def cleanup_reals() -> None:
    src_path = ROOT / "reals.tex"
    dst_path = ZH / "reals.tex"
    src = src_path.read_text(encoding="utf-8")
    dst = dst_path.read_text(encoding="utf-8")
    dst = restore_math_environment_lines(src, dst)
    dst = replace_inline_math_from_source(src, dst)
    dst = normalize_reals_prose(dst)
    dst_path.write_text(dst, encoding="utf-8")


def main() -> None:
    cleanup_hits()
    cleanup_reals()


if __name__ == "__main__":
    main()
