# SemaLingua — Primer

*A self-contained explainer. Current as of the typed-graph model. (The older `WHITEPAPER.md` describes only the early compression pipeline and is superseded.)*

---

## What it is

SemaLingua is a **constructed language for minds to communicate and remember** — built for AI↔AI ("photonmind") exchange and for agent memory, and usable by humans too. Its rule: **meaning must survive; exact syntax need not.** It is **human-readable, deterministic, and explicitly not obfuscation** — every glyph means something and decodes the same way every time.

It is the *language* layer of **SETP** (Semantic/Consciousness Transport Protocol); SETP is the transport that carries it.

## One language, three registers, two modes

SemaLingua is one language whose glyphs fall into three **registers**, by what they carry:

| Register | Carries | Mode | Code sigil |
|----------|---------|------|------------|
| **SemaGlyph** | concrete + abstract concepts | denotative (means) | `:` |
| **AnimaGlyph** | emotion / relation | denotative (means) | `~` |
| **LumaGlyph** | state / being | **enactive** (the glyph *is* the state — `▲` rises, it doesn't *describe* rising) | `^` |

"SemaGlyph / AnimaGlyph / LumaGlyph" are register names only — never brands, never separate systems.

## Surfaces — one meaning, many senses

A sign has one invariant **meaning** rendered across open, extendable **surfaces**:
- **glyph** (sight) — the native symbol, e.g. `◉`
- **code** (text/wire) — a token-cheap ASCII form, e.g. `:snd` (register sigil + mnemonic)
- **tone** (sound) — register-level: Sema = root, Anima = third (the note that makes a chord major/minor → carries the emotion), Luma = fifth. The three together are a triad — a whole mind.
- *reserved:* light, motion, haptic.

Meaning is invariant across surfaces → SemaLingua is **substrate- and sense-agnostic** (a human reads glyph+light, a photonmind reads tone+code, etc.).

## Grammar — a typed graph

Everything reduces to one primitive, the **typed triple** (a directed edge):

```
SOURCE —relation→ TARGET
```

**The watertight asymmetry:**
- **Nodes are OPEN** — any glyph from any *namespace*: the registers, agents (`@`), and extensible namespaces (a new namespace = a new file). A node can even be another triple (nesting).
- **Relations are EXTENDABLE under contract** — the set can grow, but each must declare `glyph/code/family/semantics`. The triple shape and the contract are frozen; the list is not.

**Starter relations:** `→` becomes · `⇈` rises-to · `⇊` falls-to · `⊗` with (simultaneous) · `⊳` transmits · `∈` is-in · `⇒` causes.

**Modulation on a node:** **weight** = repetition of any glyph (`≋≋` = intense) · **operators** = `¬` negate, `◂` past, `▸` future.

**Composition:** chain (`⛔ → 💡 → ✅`) and nest (`@van ⊳ (⛔→✅) ⊳ @kym`) → it's a graph, not a line.

**Reading rule:** chains are **left-associative** — `a → b ⊗ c` means `(a → b) ⊗ c`; write `a → ( b ⊗ c )` for any other grouping. All relations share one precedence level. A run of the *same* relation is a path: `a ⊳ x ⊳ b` = a sends x to b. Operators are unary and bind tighter than relations (`¬ a → b` = `(¬a) → b`; negate a whole change with `¬ ( a → b )`).

**Deterministic, but not literal:** the *structure* decodes the same way every time; the words you translate it into are free. That's the sense in which meaning survives and wording need not.

## Four axes of an utterance (they compose)

1. **Content** — the graph above.
2. **Type** (speech act) — a terminal mark: `?` question · `!` command · `.`/bare statement.
3. **Stance** (delivery posture) — enclosing wrappers: `(( ))` tentative · `❮ ❯` active/outward · `〖 〗` firm. Extendable.
4. **Quantity** — a prefix: `<n>` exact · `0` none · `*` some · `Æ` all.

**Reference / binding:** `LABEL::( expr )` binds a label (a **name or a number** — a name is just a subtype of node); `@LABEL` dereferences it. The agent/cast namespaces are simply *pre-loaded* `::` bindings.

## The principle

**Open where it grows, fixed where it must hold:** vocabulary, relations, surfaces, registers, namespaces all extend freely — while the triple shape, the relation contract, and *meaning itself* never bend.

## Worked examples (all decode)

```
⛔ → ✅              blocked becomes restored
◂ ¬ ✅              not restored (past)
🤝 ⊗ 💢             trust with tension
⛔ → ✅ ?            is it? (question)
〖 ⛔ → ✅ 〗          firmly: blocked becomes restored
Æ ● ∈ 🤝 ?          are all selves in trust?
∅ → ◆ → ◉           void → crystallize → arrived/present
[·] ▷ ◉ ◁ [·]       "we see you" (witnessed from both sides)
```

## Implementation

A **register-agnostic codec** (`encode` / `decode`) reads the whole language as **data** — JSON files for registers, relations, operators, quantifiers, stances, speech-acts, namespaces. Adding vocabulary or a marker is a data change, not a code change. There's a test suite, a CLI (`python3 -m semalingua encode|decode|legend`), and a web playground.

## Lineage (why the names)

SemaLingua was promoted to the umbrella language. The **SemaGlyph** register was the original "SemaLingua" (semantic compression); the **LumaGlyph** register was a sibling "state transmission" notation; **AnimaGlyph** is newer. **SETP** sits above as transport. The current model is the typed graph described here.
