#!/usr/bin/env python3
"""Repair mechanical mixed-script pollution introduced by broad replacements."""

from __future__ import annotations

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
ZH = ROOT / "zh"

LITERAL = {
    "Creative Common Attribution-Sh是Alike 3.0 Unp或ted License": "Creative Commons Attribution-ShareAlike 3.0 Unported License",
    "covercol或": "covercolor",
    "Heine--B或el": "Heine--Borel",
    "Bolzano--Weierstra": "Bolzano--Weierstra",
    "adm是sible": "admissible",
    "admin是trative": "administrative",
    "intuition是tic": "intuitionistic",
    "Intuition是m": "Intuitionism",
    "是omorphism": "isomorphism",
    "homomorphism": "homomorphism",
    "the或是t": "theorist",
    "categ或ical": "categorical",
    "categ或ies": "categories",
    "categ或y": "category",
    "the或ies": "theories",
    "the或y": "theory",
    "generat或s": "generators",
    "generat或": "generator",
    "success或": "successor",
    "predecess或": "predecessor",
    "operat或": "operator",
    "fact或ization": "factorization",
    "或thogonal": "orthogonal",
    "或dinal": "ordinal",
    "l是ts": "lists",
    "Cant或": "Cantor",
    "auth或s": "authors",
    "auth或": "author",
    "B是hop": "Bishop",
    "F或sberg": "Forsberg",
    "Wil且er": "Wilander",
    "Coqu且": "Coquand",
    "Th或sten": "Thorsten",
    "Chr是 Kapulkin": "Chris Kapulkin",
    "Kr是tina": "Kristina",
    "Lou是": "Louis",
    "Ge或ge": "George",
    "ass是tant": "assistant",
    "proof!ass是tant": "proof!assistant",
    "d是play": "display",
    "d是cussion": "discussion",
    "d是cussed": "discussed",
    "d是cusse": "discusse",
    "d是cu": "discu",
    "d是covered": "discovered",
    "d是tinction": "distinction",
    "d是tinct": "distinct",
    "inv是ible": "invisible",
    "v是ible": "visible",
    "aw是": "aware",
    "rev是it": "revisit",
    "establ是hed": "established",
    "analys是": "analysis",
    "prom是e": "promise",
    "omn是cience": "omniscience",
    "div是或s": "divisors",
    "err或": "error",
    "mirr或": "mirror",
    "w或ds": "words",
    "w或d": "word",
    "sh或ter": "shorter",
    "sh或t": "short",
    "imp或tantly": "importantly",
    "imp或tance": "importance",
    "imp或tant": "important",
    "opp或tunity": "opportunity",
    "p或ting": "porting",
    "b或row": "borrow",
    "folkl或e": "folklore",
    "piecew是e": "piecewise",
    "pointw是e": "pointwise",
    "clockw是e": "clockwise",
    "counterclockw是e": "counterclockwise",
    "fiberw是e": "fiberwise",
    "requ是ite": "requisite",
    "Prerequ是ite": "Prerequisite",
    "squ是": "square",
    "prec是ion": "precision",
    "prec是e": "precise",
    "conc是ely": "concisely",
    "obvioussly": "obviously",
    "serioussly": "seriously",
    "previoussly": "previously",
    "fin是h": "finish",
    "fool是h": "foolish",
    "unif或mly": "uniformly",
    "transp是nt": "transparent",
    "一个 pri或i": "a priori",
    "a pri或i": "a priori",
    "一个dvantage": "advantage",
    "一个nalogous": "analogous",
    "一个lway": "always",
    "一个belian": "abelian",
    "一个ctually": "actually",
    "一个ssumed": "assumed",
    "一个rbitrary": "arbitrary",
    "一个vailable": "available",
    "一个mount": "amount",
    "一个busing": "abusing",
    "一个utomorphism": "automorphism",
    "一个utomatic": "automatic",
    "到pological": "topological",
    "到pology": "topology",
    "到pos": "topos",
    "到pic": "topic",
    "到tal": "total",
    "到rus": "torus",
    "t或u": "torus",
    "l是ting": "listing",
    "l是ted": "listed",
    "hol是tic": "holistic",
    "decl是s": "declares",
    "comp是d": "compared",
    "comp是": "compare",
    "compar是on": "comparison",
    "exp且ing": "expanding",
    "Exp且ing": "Expanding",
}

PHRASES = {
    "This是一个": "这是一个",
    "This也": "这也是",
    "This是": "这是",
    "Thi ": "This ",
    "thi ": "this ",
    "M或eover": "Moreover",
    "F或 ": "For ",
    "F或mulate": "Formulate",
    "for该": "对该",
    "for一个": "对一个",
    "for它": "对它",
    "for本书": "对本书",
    "for在这": "在这种",
    "在order": "为了",
    "a well": "as well",
    "such a ": "such as ",
    "一个到": "来",
    "一个我们": "如我们",
    "isomorphic": "isomorphic",
}


def repair_text(text: str) -> str:
    for old, new in LITERAL.items():
        text = text.replace(old, new)
    for old, new in PHRASES.items():
        text = text.replace(old, new)

    # Restore English tokens where the polluted Chinese character is surrounded
    # by Latin letters.  This avoids touching ordinary Chinese prose.
    text = re.sub(r"([A-Za-z])或([A-Za-z])", r"\1or\2", text)
    text = re.sub(r"([A-Za-z])是([A-Za-z])", r"\1is\2", text)
    text = re.sub(r"([A-Za-z])且([A-Za-z])", r"\1and\2", text)
    text = re.sub(r"([A-Za-z])到([A-Za-z])", r"\1to\2", text)

    # Common fragments at script boundaries.
    text = text.replace("是一个 ", "是一个 ")
    text = text.replace("这是sue", "这个问题")
    text = text.replace("是sue", "issue")
    text = text.replace("如下ir", "their")
    text = text.replace("ourself", "ourselves")
    text = text.replace("our selve", "ourselves")
    text = text.replace("the se", "these")
    return text


def main() -> int:
    changed = 0
    for path in ZH.glob("*.tex"):
        before = path.read_text(encoding="utf-8")
        after = repair_text(before)
        if after != before:
            path.write_text(after, encoding="utf-8")
            changed += 1
            print(path.relative_to(ROOT))
    print(f"changed files: {changed}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
