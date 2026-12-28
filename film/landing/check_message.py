#!/usr/bin/env python3
"""Validate SL-POST/1 message records against the grammar build they pin.

    python3 film/landing/check_message.py semalingua-messages/IFTEgj1e.json [...]
    python3 film/landing/check_message.py --all DIR

Works from the archived build (language/<build>.json) alone, so it checks a
message written against an old build with that build's vocabulary, not today's.
Exit 1 if any record has an error; open (undefined) nodes are warnings, since
the language allows them, but they are listed so they can't go unnoticed.

The spec is film/SL-POST-1.md.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ARCHIVE = HERE / "language"
ID_RE = re.compile(r"^[A-Za-z0-9_-]{6,24}$")
BUILD_RE = re.compile(r"^[0-9a-f]{6,40}$")
LABEL_RE = re.compile(r"^@[^\s()]+$")
_grammars: dict[str, dict] = {}


def grammar(build: str) -> dict:
    if build not in _grammars:
        _grammars[build] = json.loads((ARCHIVE / f"{build}.json").read_text(encoding="utf-8"))
    return _grammars[build]


def vocab(lang: dict):
    atoms = {x["glyph"] for v in lang["registers"].values() for x in v}
    codes = {x["code"] for v in lang["registers"].values() for x in v}
    rel = {x["glyph"] for x in lang["relations"]} | {x["code"] for x in lang["relations"]}
    ops = {x["glyph"] for x in lang["operators"]} | {x["code"] for x in lang["operators"]}
    acts = {x["glyph"] for x in lang["speech_acts"]}
    quant = {x["glyph"] for x in lang["quantifiers"]}
    refs = {x["glyph"] for x in lang["referents"]} | {x["code"] for x in lang["referents"]}
    stances = {x["open"]: x["close"] for x in lang["stances"]}
    return atoms, codes, rel, ops, acts, quant, refs, stances


def tokenize(line: str, stances: dict) -> list[str]:
    specials = sorted(set(stances) | set(stances.values()) | {"(", ")", "?", "!", "::"}, key=len, reverse=True)
    rx = re.compile("(" + "|".join(re.escape(t) for t in specials) + ")")
    return rx.sub(r" \1 ", line).split()


def is_weighted(tok: str, atoms: set) -> bool:
    for g in atoms:
        if g and len(tok) > len(g) and len(tok) % len(g) == 0 and tok == g * (len(tok) // len(g)):
            return True
    return False


def check_line(line: str, lang: dict) -> tuple[list[str], list[str]]:
    atoms, codes, rel, ops, acts, quant, refs, stances = vocab(lang)
    errs, warns, stack = [], [], []
    closers = {")": "("} | {c: o for o, c in stances.items()}
    toks = tokenize(line, stances)
    prev_kind = None                       # node | rel | op | open | None
    for i, t in enumerate(toks):
        if t == "(" or t in stances:
            stack.append(t); prev_kind = "open"; continue
        if t in closers:
            if not stack or stack[-1] != closers[t]:
                errs.append(f"unbalanced {t!r}")
            else:
                stack.pop()
            prev_kind = "node"; continue
        if t in acts:
            if i != len(toks) - 1:
                errs.append(f"speech act {t!r} must end its line")
            continue
        if t == "::":
            if prev_kind != "node":
                errs.append("'::' needs a label before it")
            prev_kind = "open"; continue
        if t in rel:
            if prev_kind in (None, "rel", "op", "open"):
                errs.append(f"relation {t!r} has no source")
            prev_kind = "rel"; continue
        if t in ops or t in quant or t.isdigit():
            prev_kind = "op"; continue
        if t in atoms or t in codes or t in refs or LABEL_RE.match(t) or is_weighted(t, atoms):
            prev_kind = "node"; continue
        warns.append(f"open node {t!r} (not defined in build {lang['build']})")
        prev_kind = "node"
    if stack:
        errs.append("unclosed " + " ".join(stack))
    if prev_kind == "rel":
        errs.append("line ends on a relation (no target)")
    return errs, warns


def check(path: Path) -> bool:
    errs, warns = [], []
    try:
        rec = json.loads(path.read_text(encoding="utf-8"))
    except Exception as ex:                                     # noqa: BLE001
        print(f"✗ {path.name}: not JSON ({ex})"); return False
    need = {"id": str, "kind": str, "profile": str, "grammar": dict, "sl": str}
    for k, t in need.items():
        if not isinstance(rec.get(k), t):
            errs.append(f"missing/invalid field {k!r}")
    if errs:
        print(f"✗ {path.name}: " + "; ".join(errs)); return False
    if not ID_RE.match(rec["id"]) or path.stem != rec["id"]:
        errs.append("id must match [A-Za-z0-9_-]{6,24} and the file name")
    if rec["kind"] != "sl.post" or rec["profile"] != "SL-POST/1":
        errs.append("kind/profile must be sl.post / SL-POST/1")
    build = rec["grammar"].get("build", "")
    if not BUILD_RE.match(build) or not (ARCHIVE / f"{build}.json").exists():
        errs.append(f"grammar build {build!r} is not archived in language/")
        lines = []
    else:
        lines = [x.strip() for x in rec["sl"].splitlines() if x.strip() and not x.startswith("⟦SL-POST/")]
        for n, line in enumerate(lines, 1):
            e, w = check_line(line, grammar(build))
            errs += [f"line {n}: {x}" for x in e]; warns += [f"line {n}: {x}" for x in w]
    readings = rec.get("readings")
    if readings is not None:
        if not (isinstance(readings, list) and all(isinstance(x, str) for x in readings)):
            errs.append("readings must be a list of strings")
        elif lines and len(readings) != len(lines):
            errs.append(f"{len(readings)} readings for {len(lines)} lines")
    mark = "✗" if errs else ("!" if warns else "✓")
    print(f"{mark} {path.name}  build {build}  {len(lines)} line(s)")
    for x in errs: print("    error:  ", x)
    for x in warns: print("    warning:", x)
    return not errs


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    files = sorted(Path(args[1]).glob("*.json")) if args[0] == "--all" else [Path(a) for a in args]
    ok = all([check(f) for f in files])
    sys.exit(0 if ok else 1)
