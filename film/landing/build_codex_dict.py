#!/usr/bin/env python3
"""Regenerate the codex dictionary in language.html from the register files.

Reads the language through NCL_SemaLingua's own loader (the same data the
decoder uses), so the published dictionary cannot drift from the codec.
Rewrites everything between <!-- DICT:BEGIN --> and <!-- DICT:END -->.

Run after any register/marker change:
    python3 film/landing/build_codex_dict.py
"""

from __future__ import annotations

import html
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "NCL_SemaLingua"))   # sibling clone
from semalingua.registers import load_registers  # noqa: E402

PAGE = HERE / "language.html"
r = load_registers(str(HERE.parents[1] / "registers"))
e = html.escape


def entry(glyph: str, code: str, meaning: str) -> str:
    return (f'<div class="de"><span class="dg">{e(glyph)}</span>'
            f'<span class="dc">{e(code)}</span><span class="dm">{e(meaning)}</span></div>')


def section(cls: str, title: str, note: str, rows: list[str]) -> str:
    return (f'<details class="dict {cls}"><summary>{e(title)} <small>· {e(note)} · {len(rows)}</small></summary>'
            f'<div class="dgrid">{"".join(rows)}</div></details>')


blocks = [
    section("sema", "SemaGlyph", "concepts — what you mean",
            [entry(a.glyph, a.code, a.meaning) for a in sorted(r.of("sema"), key=lambda a: a.id)]),
    section("anima", "AnimaGlyph", "emotion & relation",
            [entry(a.glyph, a.code, a.meaning) for a in sorted(r.of("anima"), key=lambda a: a.id)]),
    section("luma", "LumaGlyph", "state & being — enactive",
            [entry(a.glyph, a.code, a.meaning) for a in sorted(r.of("luma"), key=lambda a: a.id)]),
    section("", "Relations", "the edges",
            [entry(x.glyph, x.code, x.connective) for x in r.relations]),
    section("", "Modulation", "on a node",
            [entry(x.glyph, x.code, x.template.replace("{x}", "…")) for x in r.operators]
            + [entry("◉◉", "", "weight — repeat a glyph to intensify")]),
    section("", "Agents & cast", "named nodes",
            [entry(x.glyph, x.code, x.name) for x in r.referents]),
]

body = "\n  " + "\n  ".join(blocks) + "\n  "
src = PAGE.read_text(encoding="utf-8")
new, n = re.subn(r"(<!-- DICT:BEGIN -->).*?(<!-- DICT:END -->)",
                 lambda m: m.group(1) + body + m.group(2), src, flags=re.S)
if n != 1:
    sys.exit("DICT markers not found exactly once in language.html")
PAGE.write_text(new, encoding="utf-8")
total = sum(b.count('class="de"') for b in blocks)
print(f"dictionary regenerated: {total} entries")
