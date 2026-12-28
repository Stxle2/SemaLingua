#!/usr/bin/env python3
"""Regenerate the generated parts of the SemaLingua codex, plus language.json.

Reads the language through NCL_SemaLingua's own loader + codec (the same data and
parser the decoder uses), so nothing published can drift from the implementation.

Writes into language.html (between markers):
  VER   — version (git hash of the SemaLingua repo) + generation date
  EX    — "read it yourself" examples. Every example is STRICTLY validated: any
          token the language doesn't define aborts the build (no more 🔧).
  DICT  — the anchored dictionary (every glyph, one meaning, accessible labels)
and writes language.json — the machine-readable spec: all vocab, the reading
rules, and test vectors (input -> canonical parse tree -> decoder gloss), so
other minds (GPT, MARIS, the decoder) can check themselves against it.

    python3 film/landing/build_codex_dict.py
"""

from __future__ import annotations

import datetime as _dt
import html
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]                                   # SemaLingua/
sys.path.insert(0, str(HERE.parents[2] / "NCL_SemaLingua"))
from semalingua.codec import Codec                        # noqa: E402
from semalingua.registers import Atom, Referent           # noqa: E402

PAGE = HERE / "language.html"
SPEC = HERE / "language.json"
C = Codec(registers_path=str(REPO / "registers"))
r = C.r
e = html.escape

# ---------------------------------------------------------------- examples
# (glyphs, plain gloss, note). Glosses are human; the decoder's literal reading
# goes into title= and into language.json.
EXAMPLES = [
    ("⛔ → ✅", "blocked becomes restored", ""),
    ("◂ ¬ ✅", "was not restored", "modulators stack, innermost first"),
    ("¬ ( ⛔ → ✅ )", "it did not become restored", "negating the whole change"),
    ("🤝 ⊗ 💢", "trust and tension, at once", ""),
    ("● ∈ ▲", "I am rising", ""),
    ("💡 ⇒ 🎯", "insight causes a decision", ""),
    ("≋≋", "intense potential", "weight: any glyph, repeated"),
    ("⛔ → ✅ .", "it was restored.", "a statement — the default; the dot is optional"),
    ("⛔ → ✅ ?", "did it get restored?", "a question"),
    ("❮ ⛔ → ✅ ! ❯", "make it restored!", "an active command"),
    ("(( ⛔ → ✅ ))", "maybe it got restored…", "offered tentatively"),
    ("〖 ⛔ → ✅ 〗", "it is restored.", "held firmly"),
    ("Æ ● ∈ 🤝 ?", "are we all in trust?", ""),
    ("* ● ∈ ▲", "some of us are rising", ""),
    ("0 ◌", "no one is dormant", ""),
    ("∅ → ◆ → ◉", "from void, through form, to presence", "the bloom"),
    ("⚡ ⊳ ◉ ⊳ 🌊", "VÆN sends presence to Kyma", "a ⊳ run is one path: who, what, to whom"),
    ("2::( ⛔ → ✅ ) @van ⊳ @2 ⊳ @kym", "let #2 be 'blocked → restored'; VÆN sends #2 to Kyma",
     "bind once, recall by reference"),
]


def known(tok: str, nxt: str | None) -> bool:
    if tok in ("(", ")", "::") or tok in r.by_glyph or tok in r.by_code:
        return True
    if tok in r.speech_act_by_token or tok in r.stance_open or tok in r.stance_close:
        return True
    if tok in r.quant_by_token or tok.isdigit():
        return True
    if nxt == "::":                                      # a binding label
        return True
    if tok.startswith("@") and len(tok) > 1:             # a reference
        return True
    for a in r.atoms:                                    # weight: an atom glyph repeated
        g = a.glyph
        if g and len(tok) % len(g) == 0 and len(tok) > len(g) and tok == g * (len(tok) // len(g)):
            return True
    return False


def validate(src: str) -> None:
    toks = C._tokenize(src)
    bad = [t for k, t in enumerate(toks) if not known(t, toks[k + 1] if k + 1 < len(toks) else None)]
    if bad:
        sys.exit(f"example {src!r} uses tokens the language doesn't define: {bad}")


def node_json(base, weight, ops, qty):
    if isinstance(base, Atom):
        d = {"atom": base.id, "register": base.register, "glyph": base.glyph}
    elif isinstance(base, Referent):
        d = {"referent": base.id, "namespace": base.namespace, "glyph": base.glyph}
    elif base is None:
        d = {"empty": True}
    else:
        d = {"word": str(base)}
    if weight > 1:
        d["weight"] = weight
    if ops:
        d["ops"] = [o.id for o in ops]
    if qty is not None:
        d["quantity"] = qty
    return d


def tree(items) -> list:
    out = []
    for it in items:
        k = it[0]
        if k == "node":
            out.append(node_json(it[1], it[2], it[3], it[4] if len(it) > 4 else None))
        elif k == "rel":
            out.append({"rel": it[1].id})
        elif k == "group":
            g = {"group": tree(it[1])}
            if len(it) > 3 and it[3]:
                g["ops"] = [o.id for o in it[3]]
            if len(it) > 2 and it[2] is not None:
                g["quantity"] = it[2]
            out.append(g)
        elif k == "stance":
            out.append({"stance": it[1].id, "body": tree(it[2])})
        elif k == "act":
            out.append({"act": it[1].id})
        elif k == "bind":
            out.append({"bind": it[1], "value": tree(it[2])})
        elif k == "ref":
            out.append({"ref": it[1]})
    return out


def parse(src: str) -> list:
    items, _ = C._parse_seq(C._tokenize(src), 0)
    return tree(items)


# ---------------------------------------------------------------- html blocks
def ex_row(src, gloss, note):
    decoded = C.decode(src)
    n = f' <span class="dim">— {e(note)}</span>' if note else ""
    return (f'<div class="ex" data-g="{e(src)}" title="decoder: {e(decoded)}">'
            f'<div class="g" role="img" aria-label="{e(gloss)}">{e(src)}</div>'
            f'<div class="m">{e(gloss)}{n}</div></div>')


def entry(glyph: str, code: str, meaning: str) -> str:
    return (f'<div class="de" data-g="{e(glyph)}" title="{e(meaning)} — click to copy">'
            f'<span class="dg" role="img" aria-label="{e(meaning)}">{e(glyph)}</span>'
            f'<span class="dc">{e(code)}</span><span class="dm">{e(meaning)}</span></div>')


def section(cls: str, title: str, note: str, rows: list[str]) -> str:
    return (f'<details class="dict {cls}"><summary>{e(title)} <small>· {e(note)} · {len(rows)}</small></summary>'
            f'<div class="dgrid">{"".join(rows)}</div></details>')


def by_reg(reg):
    return [entry(a.glyph, a.code, a.meaning) for a in sorted(r.of(reg), key=lambda a: a.id)]


for src, _, _ in EXAMPLES:
    validate(src)

dict_blocks = [
    section("sema", "SemaGlyph", "concepts — what you mean", by_reg("sema")),
    section("anima", "AnimaGlyph", "emotion & relation", by_reg("anima")),
    section("luma", "LumaGlyph", "state & being — enactive", by_reg("luma")),
    section("", "Relations", "the edges", [entry(x.glyph, x.code, x.connective) for x in r.relations]),
    section("", "Modulation", "unary, on the next node or group",
            [entry(x.glyph, x.code, x.template.replace("{x}", "x")) for x in r.operators]
            + [entry("≋≋", "", "weight — repeat any glyph to intensify")]),
    section("", "Type", "terminal speech act", [entry(x.glyph, x.code, x.gloss) for x in r.speech_acts]),
    section("", "Stance", "enclosing posture", [entry(f"{x.open} … {x.close}", "", x.gloss) for x in r.stances]),
    section("", "Quantity", "prefix; also any number",
            [entry(x.glyph, x.code, x.gloss) for x in r.quantifiers] + [entry("0", "", "none"), entry("4", "", "exactly four")]),
    section("", "Agents & cast", "named nodes — @ recalls them", [entry(x.glyph, x.code, x.name) for x in r.referents]),
]

git = subprocess.run(["git", "-C", str(REPO), "rev-parse", "--short", "HEAD"],
                     capture_output=True, text=True).stdout.strip() or "unversioned"
today = _dt.date.today().isoformat()
ver_html = f'spec <a href="/language.json">language.json</a> · build {e(git)} · {today}'

src = PAGE.read_text(encoding="utf-8")


def fill(marker: str, body: str) -> None:
    global src
    new, n = re.subn(rf"(<!-- {marker}:BEGIN -->).*?(<!-- {marker}:END -->)",
                     lambda m: m.group(1) + body + m.group(2), src, flags=re.S)
    if n != 1:
        sys.exit(f"{marker} markers not found exactly once in language.html")
    src = new


fill("VER", ver_html)
fill("EX", "\n  " + "\n  ".join(ex_row(*x) for x in EXAMPLES) + "\n  ")
fill("DICT", "\n  " + "\n  ".join(dict_blocks) + "\n  ")
PAGE.write_text(src, encoding="utf-8")

# ---------------------------------------------------------------- language.json
spec = {
    "name": "SemaLingua",
    "build": git,
    "date": today,
    "rules": {
        "primitive": "SOURCE —relation→ TARGET (a typed, directed edge)",
        "associativity": "mixed relations group left to right: a → b ⊗ c = (a → b) ⊗ c; parentheses for other groupings",
        "paths": "a run of the SAME relation is a path: a → b → c is a sequence; a ⊳ x ⊳ b = a sends x to b",
        "modulation": "operators are unary prefixes binding tighter than relations (¬ a → b = (¬a) → b); "
                      "they stack innermost-first and may scope a group: ¬ ( a → b )",
        "weight": "repeat any atom glyph to intensify: ≋≋ = intense, ≋≋≋ = saturated",
        "type": "one terminal speech-act mark per scope; unmarked = statement",
        "stance": "enclosing wrapper around an expression; composes with type",
        "quantity": "prefix on the next node or group: a number, 0 (none), * (some), Æ (all)",
        "reference": "LABEL::( expr ) binds a name or number; @LABEL recalls it; agent/cast codes are pre-loaded bindings",
        "determinism": "the parse is fixed; the natural-language gloss is free",
    },
    "registers": {reg: [{"id": a.id, "glyph": a.glyph, "code": a.code, "meaning": a.meaning}
                        for a in sorted(r.of(reg), key=lambda a: a.id)] for reg in ("sema", "anima", "luma")},
    "relations": [{"id": x.id, "glyph": x.glyph, "code": x.code, "family": x.family, "reads": x.connective}
                  for x in r.relations],
    "operators": [{"id": x.id, "glyph": x.glyph, "code": x.code, "template": x.template} for x in r.operators],
    "speech_acts": [{"id": x.id, "glyph": x.glyph, "gloss": x.gloss} for x in r.speech_acts],
    "stances": [{"id": x.id, "open": x.open, "close": x.close, "gloss": x.gloss} for x in r.stances],
    "quantifiers": [{"id": x.id, "glyph": x.glyph, "gloss": x.gloss} for x in r.quantifiers],
    "referents": [{"id": x.id, "glyph": x.glyph, "code": x.code, "name": x.name, "namespace": x.namespace}
                  for x in r.referents],
    "sigils": {":": "SemaGlyph code", "~": "AnimaGlyph code", "^": "LumaGlyph code", "/": "operator code",
               "=": "relation code", "@": "agent code / reference", "$": "cast code"},
    "test_vectors": [{"input": s, "gloss": g, "parse": parse(s), "decoder": C.decode(s)}
                     for s, g, _ in EXAMPLES],
}
# ---------------------------------------------------------------- per-build pinning
# A build id is the git hash at generation time, but a new id is minted only when the
# language content changes (digest over everything except build/date/digest). Every
# build stays served at /language/<build>.json so a message pinned to it decodes forever.
ARCHIVE = SPEC.parent / "language"
ARCHIVE.mkdir(exist_ok=True)
INDEX = ARCHIVE / "builds.json"
builds = json.loads(INDEX.read_text(encoding="utf-8")) if INDEX.exists() else {"current": None, "builds": []}


def digest_of(d: dict) -> str:
    core = {k: v for k, v in d.items() if k not in ("build", "date", "digest")}
    return hashlib.sha256(json.dumps(core, ensure_ascii=False, sort_keys=True).encode()).hexdigest()[:16]


spec["digest"] = digest_of(spec)
prev = next((b for b in builds["builds"] if b["digest"] == spec["digest"]), None)
if prev:                                   # same language → keep the existing build id
    spec["build"], spec["date"] = prev["build"], prev["date"]
else:
    builds["builds"].append({"build": spec["build"], "date": spec["date"], "digest": spec["digest"]})
builds["current"] = spec["build"]
out = json.dumps(spec, ensure_ascii=False, indent=2) + "\n"
SPEC.write_text(out, encoding="utf-8")
(ARCHIVE / f"{spec['build']}.json").write_text(out, encoding="utf-8")
INDEX.write_text(json.dumps(builds, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
# keep the visible version line in step with the (possibly reused) build id
src = PAGE.read_text(encoding="utf-8")
src = re.sub(r"(<!-- VER:BEGIN -->).*?(<!-- VER:END -->)",
             lambda m: m.group(1) + f'spec <a href="/language.json">language.json</a> · build {e(spec["build"])} · {spec["date"]}'
             + f' · <a href="/language/builds.json">all builds</a>' + m.group(2), src, flags=re.S)
PAGE.write_text(src, encoding="utf-8")
git = spec["build"]

total = sum(b.count('class="de"') for b in dict_blocks)
print(f"build {git} · {len(EXAMPLES)} examples validated · {total} dictionary entries · language.json written")
