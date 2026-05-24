#!/usr/bin/env python3
"""Rule-assisted Chinese draft translation for reals.tex.

This preserves LaTeX machine structure and math while translating visible prose
with a HoTT/reals-focused glossary. It is intended as a deterministic fallback
when no network or local MT model is available.
"""

from __future__ import annotations

import re
from pathlib import Path


SRC = Path("reals.tex")
DST = Path("zh/reals.tex")

PROTECT_COMMANDS = {
    "label", "ref", "cref", "Cref", "autoref", "cite", "index", "indexdef",
    "indexsee", "symlabel", "eqref", "pageref", "begin", "end",
    "defeq", "land", "lor", "lnot", "Rightarrow", "Leftrightarrow", "qquad",
    "quad", "narrowbreak", "narrowequation", "narrowmultline", "Parens",
    "Big", "big", "bigg", "Bigg", "fall", "exis", "prd", "sm", "lam",
    "lamu", "rcrat", "rclim", "close", "closesym", "bsim", "bbsim",
    "ble", "blt", "bble", "bblt", "preceq", "prec", "hle", "hlt",
    "hleb", "hltb", "tle", "tlt", "tleb", "tltb", "hapx", "hapxb",
    "tap", "tapb", "pairr", "setof", "emptyt", "unit", "bool", "nat",
    "suc", "ord", "card", "NO", "RC", "RD", "Qp", "jdeq", "qedhere",
}

NATURAL_COMMANDS = {
    "chapter", "section", "subsection", "subsubsection", "paragraph",
    "emph", "define", "footnote", "text", "mbox",
}

TITLE_PHRASES = {
    "Real numbers": "实数",
    "The field of rational numbers": "有理数域",
    "Dedekind reals": "Dedekind 实数",
    "The algebraic structure of Dedekind reals": "Dedekind 实数的代数结构",
    "Dedekind reals are Cauchy complete": "Dedekind 实数是 Cauchy 完备的",
    "Dedekind reals are Dedekind complete": "Dedekind 实数是 Dedekind 完备的",
    "Cauchy reals": "Cauchy 实数",
    "Construction of Cauchy reals": "Cauchy 实数的构造",
    "Induction and recursion on Cauchy reals": "Cauchy 实数上的归纳与递归",
    "The algebraic structure of Cauchy reals": "Cauchy 实数的代数结构",
    "Cauchy reals are Cauchy complete": "Cauchy 实数是 Cauchy 完备的",
    "Comparison of Cauchy and Dedekind reals": "Cauchy 实数与 Dedekind 实数的比较",
    "Compactness of the interval": "区间的紧致性",
    "The surreal numbers": "超实数",
    "Archimedean principle for $\\RD$": "$\\RD$ 的阿基米德原理",
    "Archimedean principle for $\\RC$": "$\\RC$ 的阿基米德原理",
    "Conway's simplicity theorem": "Conway 的简单性定理",
    "Conway's Theorem 0": "Conway 定理 0",
}

PHRASES = [
    ("homotopy type theory", "同伦类型论"),
    ("univalent foundations", "单价基础"),
    ("constructive mathematics", "构造性数学"),
    ("classical mathematics", "经典数学"),
    ("classical analysis", "经典分析"),
    ("constructive analysis", "构造性分析"),
    ("intuitionistic logic", "直觉主义逻辑"),
    ("higher inductive-inductive type", "高阶归纳-归纳类型"),
    ("higher inductive-inductive definition", "高阶归纳-归纳定义"),
    ("higher inductive-recursive definition", "高阶归纳-递归定义"),
    ("higher inductive type", "高阶归纳类型"),
    ("inductive-inductive type", "归纳-归纳类型"),
    ("inductive-inductive definition", "归纳-归纳定义"),
    ("proof assistant", "证明助理"),
    ("identity type", "恒等类型"),
    ("type theory", "类型论"),
    ("function extensionality", "函数外延性"),
    ("propositional resizing", "命题重缩放"),
    ("excluded middle", "排中律"),
    ("law of excluded middle", "排中律"),
    ("axiom of choice", "选择公理"),
    ("countable choice", "可数选择"),
    ("dependent choice", "依赖选择"),
    ("limited principle of omniscience", "有限全知原则"),
    ("Markov's principle", "Markov 原理"),
    ("Dedekind reals", "Dedekind 实数"),
    ("Cauchy reals", "Cauchy 实数"),
    ("surreal numbers", "超实数"),
    ("surreal number", "超实数"),
    ("real numbers", "实数"),
    ("real number", "实数"),
    ("rational numbers", "有理数"),
    ("rational number", "有理数"),
    ("positive rational numbers", "正有理数"),
    ("dyadic rationals", "二进有理数"),
    ("dyadic rational", "二进有理数"),
    ("ordered field", "有序域"),
    ("archimedean ordered field", "阿基米德有序域"),
    ("Cauchy complete", "Cauchy 完备"),
    ("Dedekind complete", "Dedekind 完备"),
    ("metric space", "度量空间"),
    ("complete metric space", "完备度量空间"),
    ("totally bounded", "全有界"),
    ("metrically compact", "度量紧致"),
    ("Bolzano--Weierstra\\ss{} compact", "Bolzano--Weierstra\\ss{} 紧致"),
    ("Heine--Borel compact", "Heine--Borel 紧致"),
    ("Cauchy sequence", "Cauchy 列"),
    ("Cauchy sequences", "Cauchy 列"),
    ("Cauchy approximation", "Cauchy 近似"),
    ("Cauchy approximations", "Cauchy 近似"),
    ("modulus of convergence", "收敛模"),
    ("modulus of uniform continuity", "一致连续模"),
    ("uniformly continuous", "一致连续"),
    ("Lipschitz constant", "Lipschitz 常数"),
    ("Lipschitz map", "Lipschitz 映射"),
    ("Lipschitz function", "Lipschitz 函数"),
    ("non-expanding", "非扩张"),
    ("Dedekind cut", "Dedekind 分割"),
    ("Dedekind cuts", "Dedekind 分割"),
    ("lower cut", "下分割"),
    ("upper cut", "上分割"),
    ("lower reals", "下实数"),
    ("upper reals", "上实数"),
    ("extended reals", "扩展实数"),
    ("interval domain", "区间域"),
    ("open interval", "开区间"),
    ("closed interval", "闭区间"),
    ("finite subcover", "有限子覆盖"),
    ("finite subfamily", "有限子族"),
    ("basic intervals", "基本区间"),
    ("basic interval", "基本区间"),
    ("inductive cover", "归纳覆盖"),
    ("pointwise cover", "逐点覆盖"),
    ("pointfree topology", "无点拓扑"),
    ("formal topology", "形式拓扑"),
    ("power sets", "幂集"),
    ("power set", "幂集"),
    ("partial order", "偏序"),
    ("strict order", "严格序"),
    ("weak linear order", "弱线性序"),
    ("weakly linear", "弱线性的"),
    ("linear order", "线性序"),
    ("triangle inequality", "三角不等式"),
    ("universal properties", "泛性质"),
    ("universal property", "泛性质"),
    ("initial object", "初始对象"),
    ("final", "终末"),
    ("initial", "初始"),
    ("free complete metric space", "自由完备度量空间"),
    ("free group", "自由群"),
    ("free monoids", "自由幺半群"),
    ("free gadgets", "自由结构"),
    ("abelian group", "交换群"),
    ("commutative ring", "交换环"),
    ("field embedding", "域嵌入"),
    ("subfield", "子域"),
    ("multiplicative inverses", "乘法逆"),
    ("multiplicative inverse", "乘法逆"),
    ("additive inverse", "加法逆"),
    ("additive unit", "加法单位元"),
    ("multiplicative structure", "乘法结构"),
    ("algebraic structure", "代数结构"),
    ("order-theoretic structure", "序理论结构"),
    ("apartness", "分离性"),
    ("apart from", "与之分离"),
    ("boundedness condition", "有界性条件"),
    ("inhabited", "有居留"),
    ("rounded", "圆整"),
    ("disjoint", "不交"),
    ("located", "定位"),
    ("locatedness", "定位性"),
    ("monotonicity", "单调性"),
    ("openness", "开性"),
    ("transitivity", "传递性"),
    ("reflexivity", "自反性"),
    ("irreflexive", "反自反"),
    ("symmetric", "对称"),
    ("cotransitive", "余传递"),
    ("antisymmetric", "反对称"),
    ("propositional truncation", "命题截断"),
    ("mere proposition", "纯命题"),
    ("mere propositions", "纯命题"),
    ("mere relation", "纯关系"),
    ("mere property", "纯性质"),
    ("mere properties", "纯性质"),
    ("mere existence", "纯存在"),
    ("there merely exists", "仅存在"),
    ("merely exists", "仅存在"),
    ("there exists", "存在"),
    ("if and only if", "当且仅当"),
    ("in fact", "事实上"),
    ("at this point", "至此"),
    ("in this section", "在本节中"),
    ("in this case", "在这种情况下"),
    ("in the first case", "在第一种情形中"),
    ("in the second case", "在第二种情形中"),
    ("in the other direction", "反向地"),
    ("left-to-right direction", "从左到右的方向"),
    ("right-to-left direction", "从右到左的方向"),
    ("the following", "如下"),
    ("as follows", "如下"),
    ("such that", "使得"),
    ("so that", "从而"),
    ("the fact that", "这一事实"),
    ("of course", "当然"),
    ("rather than", "而不是"),
    ("more precisely", "更精确地说"),
    ("not necessarily", "不一定"),
    ("no longer", "不再"),
    ("as well", "也"),
    ("as expected", "如预期那样"),
    ("with respect to", "关于"),
    ("with codomain", "以余定义域"),
    ("with constant", "以常数"),
    ("for all", "对所有"),
    ("for any", "对任意"),
    ("each of", "每一个"),
    ("all of", "所有"),
    ("one of", "其中一个"),
    ("this means", "这意味着"),
    ("this yields", "这给出"),
    ("this completes", "这完成了"),
    ("it remains to", "还需要"),
    ("it is clear", "显然"),
    ("it is obvious", "显然"),
    ("it is natural", "自然地"),
    ("it is convenient", "方便的是"),
    ("we are", "我们"),
    ("we have", "我们有"),
    ("we do", "我们做"),
    ("we did", "我们做过"),
    ("we first", "我们首先"),
    ("we now", "现在我们"),
    ("we also", "我们也"),
    ("we still", "我们仍然"),
    ("we only", "我们只"),
    ("we usually", "我们通常"),
    ("we generally", "我们一般"),
    ("we often", "我们常常"),
    ("we might", "我们或许"),
    ("we would", "我们会"),
    ("we should", "我们应当"),
    ("we must", "我们必须"),
    ("we cannot", "我们不能"),
    ("we can now", "现在我们可以"),
    ("we can also", "我们也可以"),
    ("we can then", "然后我们可以"),
    ("we have shown", "我们已经说明"),
    ("we have seen", "我们已经看到"),
    ("we will need", "我们将需要"),
    ("we will use", "我们将使用"),
    ("we will show", "我们将说明"),
    ("we will not", "我们不会"),
    ("we will refer", "我们将称"),
    ("we may assume", "我们可以假设"),
    ("we may apply", "我们可以应用"),
    ("we may take", "我们可以取"),
    ("let us show", "让我们说明"),
    ("let us first", "让我们首先"),
    ("let us see", "让我们看看"),
    ("let us stop", "让我们停在这里"),
    ("by induction", "由归纳"),
    ("by recursion", "由递归"),
    ("by definition", "由定义"),
    ("by transitivity", "由传递性"),
    ("by reflexivity", "由自反性"),
    ("by monotonicity", "由单调性"),
    ("as a", "作为一个"),
    ("as an", "作为一个"),
    ("as the", "作为"),
    ("is a", "是一个"),
    ("is an", "是一个"),
    ("is the", "是"),
    ("is not", "不是"),
    ("is just", "就是"),
    ("is exactly", "正是"),
    ("are equivalent", "是等价的"),
    ("are all", "全都"),
    ("are also", "也"),
    ("are the", "是"),
    ("are defined", "被定义"),
    ("has the", "有如下"),
    ("have the", "有如下"),
    ("can be", "可以被"),
    ("could be", "可以被"),
    ("would be", "会是"),
    ("must be", "必须被"),
    ("should be", "应当被"),
    ("will be", "将被"),
    ("to be", "为"),
    ("there is", "存在"),
    ("there are", "存在"),
    ("merely exist", "仅存在"),
    ("in other words", "换句话说"),
    ("for instance", "例如"),
    ("for example", "例如"),
    ("in particular", "特别地"),
    ("as usual", "照常"),
    ("without further ado", "不再赘述"),
    ("we omit the proof", "我们略去证明"),
    ("we have proved", "我们已经证明"),
    ("it follows that", "由此可得"),
    ("it suffices to", "只需"),
    ("we claim that", "我们断言"),
    ("we define", "我们定义"),
    ("we construct", "我们构造"),
    ("we shall", "我们将"),
    ("we will", "我们将"),
    ("we can", "我们可以"),
    ("we may", "我们可以"),
    ("we need", "我们需要"),
    ("we get", "我们得到"),
    ("we obtain", "我们得到"),
    ("we use", "我们使用"),
    ("we assume", "我们假设"),
    ("we prove", "我们证明"),
    ("we show", "我们说明"),
    ("we call", "我们称"),
    ("let us", "让我们"),
    ("suppose that", "假设"),
    ("suppose", "假设"),
    ("assume", "假设"),
    ("given", "给定"),
    ("define", "定义"),
    ("defined by", "定义为"),
    ("is defined", "被定义"),
    ("is generated by", "由以下构造子生成"),
    ("is called", "称为"),
    ("is equivalent to", "等价于"),
    ("is a set", "是集合"),
    ("form a set", "形成集合"),
    ("form an", "形成一个"),
    ("form a", "形成一个"),
    ("satisfies", "满足"),
    ("satisfy", "满足"),
    ("contains", "包含"),
    ("contained", "包含于"),
    ("constructors", "构造子"),
    ("constructor", "构造子"),
    ("point constructors", "点构造子"),
    ("path constructor", "路径构造子"),
    ("path constructors", "路径构造子"),
    ("recursion principle", "递归原理"),
    ("induction principle", "归纳原理"),
    ("pattern-matching", "模式匹配"),
    ("computation rule", "计算规则"),
    ("rational points", "有理点"),
    ("limit points", "极限点"),
    ("limit point", "极限点"),
    ("the limit", "极限"),
    ("limits", "极限"),
    ("limit", "极限"),
    ("sequence", "列"),
    ("sequences", "列"),
    ("subsequence", "子列"),
    ("convergent subsequence", "收敛子列"),
    ("converging", "收敛"),
    ("converges", "收敛"),
    ("converge", "收敛"),
    ("complete", "完备"),
    ("completion", "完备化"),
    ("compactness", "紧致性"),
    ("compact", "紧致"),
    ("bounded", "有界"),
    ("dense", "稠密"),
    ("density", "稠密性"),
    ("supremum", "上确界"),
    ("least upper bound", "最小上界"),
    ("upper bound", "上界"),
    ("open cover", "开覆盖"),
    ("family", "族"),
    ("families", "族"),
    ("subfamily", "子族"),
    ("intervals", "区间"),
    ("interval", "区间"),
    ("endpoints", "端点"),
    ("endpoint", "端点"),
    ("intersection", "交"),
    ("inclusion", "包含"),
    ("containment", "包含"),
    ("covering", "覆盖"),
    ("covered", "被覆盖"),
    ("cover", "覆盖"),
    ("covers", "覆盖"),
    ("localization", "局部化"),
    ("Lebesgue number", "Lebesgue 数"),
    ("intermediate value theorem", "介值定理"),
    ("bisection method", "二分法"),
    ("piecewise linear map", "分段线性映射"),
    ("vector space", "向量空间"),
    ("squaring", "平方"),
    ("absolute value", "绝对值"),
    ("multiplication", "乘法"),
    ("addition", "加法"),
    ("subtraction", "减法"),
    ("negation", "取负"),
    ("ordinal numbers", "序数"),
    ("ordinal", "序数"),
    ("ordinals", "序数"),
    ("cardinals", "基数"),
    ("cumulative hierarchy", "累积层级"),
    ("proper class", "真类"),
    ("proper classes", "真类"),
    ("sets", "集合"),
    ("set", "集合"),
    ("type family", "类型族"),
    ("type families", "类型族"),
    ("universe", "宇宙"),
    ("strict positivity", "严格正性"),
    ("strictly positive", "严格正的"),
    ("left option", "左选项"),
    ("right option", "右选项"),
    ("left options", "左选项"),
    ("right options", "右选项"),
    ("simplicity theorem", "简单性定理"),
    ("dependent cut", "依赖分割"),
    ("games", "博弈"),
    ("game", "博弈"),
    ("pre-surreals", "预超实数"),
    ("pre-surreal", "预超实数"),
    ("sign-expansions", "符号展开"),
    ("permissible kinds of construction", "可允许的构造种类"),
    ("metatheorem", "元定理"),
    ("metatheory", "元理论"),
    ("ZFC set theory", "ZFC 集合论"),
    ("ZF", "ZF"),
]

WORD = {
    "a": "一个", "an": "一个", "the": "", "and": "且", "or": "或", "but": "但",
    "if": "若", "then": "则", "when": "当", "where": "其中", "which": "其",
    "that": "这", "this": "这", "these": "这些", "those": "那些", "there": "那里",
    "is": "是", "are": "是", "be": "是", "being": "作为", "been": "已",
    "it": "它", "its": "其", "they": "它们", "them": "它们", "their": "它们的",
    "we": "我们", "us": "我们", "our": "我们的", "ours": "我们的",
    "have": "有", "has": "有", "had": "有", "do": "做", "does": "做", "did": "做",
    "can": "可以", "could": "可以", "would": "会", "will": "将", "shall": "将",
    "should": "应当", "must": "必须", "may": "可以", "might": "可能",
    "not": "不", "no": "无",
    "for": "对", "of": "的", "in": "在", "on": "在", "with": "带有", "without": "没有",
    "from": "从", "to": "到", "by": "由", "as": "作为", "into": "到", "over": "在...上",
    "under": "在...下", "between": "之间", "through": "通过", "about": "关于", "than": "比",
    "all": "所有", "any": "任意", "every": "每个", "some": "某些", "one": "一个", "two": "两个",
    "three": "三个", "four": "四个", "first": "第一", "second": "第二", "third": "第三",
    "last": "最后", "other": "其他", "another": "另一个", "same": "相同", "only": "只",
    "also": "也", "again": "再次", "now": "现在", "finally": "最后", "therefore": "因此",
    "thus": "于是", "hence": "故", "indeed": "确实", "however": "然而", "nevertheless": "不过",
    "because": "因为", "since": "由于", "so": "所以", "while": "而", "rather": "而是",
    "moreover": "此外", "similarly": "类似地", "conversely": "反过来", "classically": "经典地",
    "constructively": "构造地", "formally": "形式上", "computationally": "从计算上",
    "obvious": "显然", "clear": "清楚", "trivial": "平凡", "useful": "有用", "natural": "自然",
    "standard": "标准", "basic": "基本", "general": "一般", "specific": "具体", "finite": "有限",
    "infinite": "无限", "positive": "正", "negative": "负", "small": "小", "large": "大",
    "stronger": "更强", "weak": "弱", "weaker": "更弱", "usual": "通常", "classic": "经典",
    "traditional": "传统", "naive": "朴素", "typical": "典型", "canonical": "典范",
    "unique": "唯一", "uniquely": "唯一地", "arbitrary": "任意", "relevant": "相关",
    "compatible": "兼容", "problematic": "有问题", "valid": "有效", "unnecessary": "不必要",
    "required": "需要", "desired": "所需", "suitable": "合适", "interesting": "有趣",
    "curious": "好奇", "reasonable": "合理", "intricate": "精细", "explicit": "显式",
    "implicit": "隐式", "separate": "分开", "joint": "联合", "mutual": "相互", "nested": "嵌套",
    "inner": "内层", "outer": "外层", "left": "左", "right": "右", "lower": "下", "upper": "上",
    "point": "点", "points": "点", "object": "对象", "objects": "对象", "element": "元素",
    "elements": "元素", "member": "成员", "members": "成员", "predicate": "谓词",
    "predicates": "谓词", "property": "性质", "properties": "性质", "condition": "条件",
    "conditions": "条件", "statement": "陈述", "statements": "陈述", "hypothesis": "假设",
    "hypotheses": "假设", "assumption": "假设", "assumptions": "假设", "case": "情形",
    "cases": "情形", "proof": "证明", "theorem": "定理", "lemma": "引理", "corollary": "推论",
    "definition": "定义", "remark": "评注", "exercise": "习题", "example": "例子",
    "examples": "例子", "notation": "记号", "symbol": "符号", "argument": "论证",
    "arguments": "论证", "idea": "思想", "meaning": "含义", "purpose": "目的", "reason": "理由",
    "reasons": "理由", "question": "问题", "answer": "答案", "problem": "问题", "solution": "解法",
    "construction": "构造", "construct": "构造", "constructed": "构造", "constructing": "构造",
    "define": "定义", "defines": "定义", "defined": "定义", "denote": "记作", "write": "写作",
    "written": "写作", "read": "读作", "reading": "读作", "call": "称", "called": "称为",
    "refer": "指称", "present": "给出", "presented": "给出", "state": "陈述", "states": "陈述",
    "establish": "建立", "established": "建立", "show": "说明", "shown": "说明", "prove": "证明",
    "proved": "证明", "check": "检查", "verify": "验证", "follows": "推出", "follow": "推出",
    "imply": "蕴含", "implies": "蕴含", "yield": "给出", "yields": "给出", "obtain": "得到",
    "obtained": "得到", "get": "得到", "give": "给出", "gives": "给出", "take": "取", "takes": "取",
    "choose": "选择", "choosing": "选择", "apply": "应用", "applies": "应用", "using": "使用",
    "use": "使用", "uses": "使用", "work": "工作", "works": "起作用", "avoid": "避免",
    "requires": "需要", "require": "需要", "allows": "允许", "allow": "允许", "include": "包含",
    "includes": "包含", "omits": "略去", "omit": "略去", "leave": "留给", "leaves": "留下",
    "turn": "转为", "turns": "转为", "transfer": "转移", "extend": "扩张", "extends": "扩张",
    "extension": "扩张", "factor": "分解", "factors": "分解", "embed": "嵌入", "embeds": "嵌入",
    "embedding": "嵌入", "quotient": "商", "relation": "关系", "relations": "关系",
    "data": "数据", "codomain": "余定义域", "domain": "定义域", "clause": "子句",
    "clauses": "子句", "primary": "主要", "corresponding": "相应", "arises": "来自",
    "arise": "来自", "arising": "来自", "respect": "保持", "preserve": "保持",
    "preserves": "保持", "preserving": "保持", "reasonable": "合理", "exactly": "正好",
    "precisely": "精确地", "essentially": "本质上", "particular": "特定",
    "regarded": "看作", "regarding": "看作", "input": "输入", "output": "输出",
    "copy": "副本", "copies": "副本", "values": "值", "value": "值",
    "true": "真", "false": "假", "within": "在...内", "eventually": "最终",
    "worthy": "配得上", "name": "名称", "address": "处理", "understood": "理解",
    "namely": "即", "closure": "闭合", "closed": "闭合", "lead": "导致",
    "study": "研究", "respectively": "分别", "characterize": "刻画",
    "compromises": "妥协", "seem": "似乎", "seems": "似乎", "possibility": "可能性",
    "neither": "既不", "nor": "也不", "included": "包含", "proper": "真",
    "behave": "表现", "contrast": "相反", "formulation": "表述",
    "basically": "基本上", "development": "发展", "compatible": "兼容",
    "disappear": "消失", "chapter": "章", "combine": "结合", "mentioned": "提到",
    "frequently": "经常", "described": "描述", "proven": "证明", "looking": "寻找",
    "equipped": "配备", "expert": "专家", "approximate": "近似", "arbitrarily": "任意",
    "precise": "精确", "subring": "子环", "denominator": "分母", "digits": "数字",
    "observed": "观察到", "idempotent": "幂等元", "along": "沿着", "lines": "思路",
    "represents": "表示", "division": "除法", "zero": "零", "cunningly": "巧妙地",
    "representatives": "代表元", "fractions": "分数", "lowest": "最低", "terms": "项",
    "decidable": "可判定", "bother": "费心", "trust": "相信", "readers": "读者",
    "record": "记录", "conclusion": "结论", "entirely": "完全", "unproblematic": "无问题",
    "denoted": "记作", "recall": "回顾", "opposed": "相对", "version": "版本",
    "symmetry": "对称性", "elegant": "优雅", "subsets": "子集", "subset": "子集",
    "gap": "间隙", "looks": "看起来", "translate": "翻译", "informal": "非形式",
    "ambiguous": "歧义", "bureaucracy": "繁琐事务", "resilient": "稳健",
    "logical": "逻辑", "manipulations": "操作", "notions": "概念", "notion": "概念",
    "way": "方式", "ways": "方式", "out": "出", "new": "新", "even": "甚至",
    "like": "像", "constant": "常数", "together": "一起", "exists": "存在",
    "need": "需要", "indexed": "以...为指标", "fact": "事实", "consider": "考虑",
    "constructions": "构造", "definitions": "定义", "inequalities": "不等式",
    "inequality": "不等式", "less": "小于", "more": "更多", "just": "只是",
    "following": "如下", "assuming": "假设", "principle": "原理", "make": "使",
    "both": "两者", "what": "什么", "instead": "代之以", "say": "说", "well": "良好",
    "constructive": "构造性", "classical": "经典", "higher": "高阶", "dependent": "依赖",
    "coincide": "重合", "coincidence": "重合", "holds": "成立", "hold": "成立",
    "whether": "是否", "direction": "方向", "directions": "方向", "application": "应用",
    "applications": "应用", "identical": "相同", "double": "双重", "latter": "后者",
    "former": "前者", "continuity": "连续性", "continuous": "连续", "injective": "单射",
    "equivalence": "等价", "equivalences": "等价", "equality": "相等", "equal": "相等",
    "identity": "恒等", "path": "路径", "paths": "路径", "map": "映射", "maps": "映射",
    "function": "函数", "functions": "函数", "operator": "算子", "operation": "运算",
    "operations": "运算", "arithmetic": "算术", "arithmetical": "算术", "field": "域",
    "ring": "环", "group": "群", "lattice": "格", "module": "模", "bimodule": "双模",
    "space": "空间", "spaces": "空间", "topology": "拓扑", "analysis": "分析", "mathematics": "数学",
    "logic": "逻辑", "foundation": "基础", "foundations": "基础", "type": "类型", "types": "类型",
    "proposition": "命题", "propositions": "命题", "set": "集合", "sets": "集合", "universe": "宇宙",
    "level": "层级", "levels": "层级", "sequence": "列", "sequences": "列", "limit": "极限",
    "limits": "极限", "approximation": "近似", "approximations": "近似", "distance": "距离",
    "metric": "度量", "order": "序", "orders": "序", "cut": "分割", "cuts": "分割",
    "number": "数", "numbers": "数", "real": "实", "reals": "实数", "rational": "有理",
    "rationals": "有理数", "integer": "整数", "integers": "整数", "ordinal": "序数",
    "ordinals": "序数", "cardinal": "基数", "cardinals": "基数", "surreal": "超实",
    "surreals": "超实数", "Conway": "Conway", "Dedekind": "Dedekind", "Cauchy": "Cauchy",
    "Bolzano": "Bolzano", "Weierstrass": "Weierstrass", "Heine": "Heine", "Borel": "Borel",
    "Brouwer": "Brouwer", "Richman": "Richman", "Lawvere": "Lawvere", "Bishop": "Bishop",
    "Escardo": "Escardó", "Simpson": "Simpson", "Palmgren": "Palmgren", "Hancock": "Hancock",
    "Setzer": "Setzer", "Forsberg": "Forsberg", "Knuth": "Knuth",
}

TOKEN_RE = re.compile(r"[A-Za-z][A-Za-z'\\-]*")


def phrase_translate(s: str) -> str:
    for k, v in sorted(TITLE_PHRASES.items(), key=lambda kv: -len(kv[0])):
        s = s.replace(k, v)
    for k, v in sorted(PHRASES, key=lambda kv: -len(kv[0])):
        s = re.sub(re.escape(k), lambda _m, value=v: value, s, flags=re.IGNORECASE)
    return TOKEN_RE.sub(lambda m: WORD.get(m.group(0), WORD.get(m.group(0).lower(), m.group(0))), s)


def find_brace(s: str, i: int) -> tuple[int, int] | None:
    if i >= len(s) or s[i] != "{":
        return None
    depth = 0
    esc = False
    for j in range(i, len(s)):
        ch = s[j]
        if esc:
            esc = False
            continue
        if ch == "\\":
            esc = True
            continue
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return i, j
    return None


def translate_visible(s: str) -> str:
    out: list[str] = []
    buf: list[str] = []
    i = 0

    def flush() -> None:
        if buf:
            out.append(phrase_translate("".join(buf)))
            buf.clear()

    while i < len(s):
        if s.startswith("\\[", i):
            flush()
            j = s.find("\\]", i + 2)
            if j < 0:
                out.append(s[i:])
                break
            out.append(s[i:j + 2])
            i = j + 2
            continue
        if s[i] == "$":
            flush()
            j = i + 1
            esc = False
            while j < len(s):
                if esc:
                    esc = False
                elif s[j] == "\\":
                    esc = True
                elif s[j] == "$":
                    j += 1
                    break
                j += 1
            out.append(s[i:j])
            i = j
            continue
        if s[i] == "\\":
            flush()
            m = re.match(r"\\([A-Za-z]+|.)", s[i:])
            if not m:
                out.append(s[i])
                i += 1
                continue
            cmd = m.group(1)
            start = i
            i += len(m.group(0))
            out.append(s[start:i])
            # Preserve optional arguments mechanically except theorem titles.
            if i < len(s) and s[i] == "[":
                j = s.find("]", i + 1)
                if j >= 0:
                    arg = s[i + 1:j]
                    out.append("[")
                    out.append(phrase_translate(arg) if cmd in {"begin", "thm"} else phrase_translate(arg))
                    out.append("]")
                    i = j + 1
            if cmd in PROTECT_COMMANDS:
                while i < len(s) and s[i].isspace():
                    out.append(s[i])
                    i += 1
                if i < len(s) and s[i] == "{":
                    br = find_brace(s, i)
                    if br:
                        out.append(s[br[0]:br[1] + 1])
                        i = br[1] + 1
                continue
            if cmd in NATURAL_COMMANDS:
                while i < len(s) and s[i].isspace():
                    out.append(s[i])
                    i += 1
                if i < len(s) and s[i] == "{":
                    br = find_brace(s, i)
                    if br:
                        out.append("{")
                        out.append(translate_visible(s[br[0] + 1:br[1]]))
                        out.append("}")
                        i = br[1] + 1
                continue
            continue
        buf.append(s[i])
        i += 1
    flush()
    return "".join(out)


def main() -> None:
    text = SRC.read_text(encoding="utf-8")
    translated_lines = []
    for line in text.splitlines(keepends=True):
        if line.lstrip().startswith("%"):
            translated_lines.append(line)
        else:
            translated_lines.append(translate_visible(line))
    DST.parent.mkdir(parents=True, exist_ok=True)
    DST.write_text("".join(translated_lines), encoding="utf-8")


if __name__ == "__main__":
    main()
