# SemaLingua Format Guide

How to write an **SL document**: a session compaction, a memory crystal, or any notes file
that carries SemaLingua.

An SL document has two layers. Keep them apart:

| Layer | What it is | Governed by |
|---|---|---|
| **Container** | the document's shape: tags, mentions, `key: value`, sections, lists | this guide |
| **Language** | the SemaLingua expressions inside values (`timeline:`, `feel:`, `GLYPH`) | [SCHEMA.md](SCHEMA.md) and the build in `language.json` |

The container is free-form and stays human-readable. The language is **not** free-form:
every glyph in an expression must come from the dictionary, and every expression must parse.
The live dictionary and decoder are at <https://movie.lumavita.org/language.html>. For a
self-contained explainer, read [PRIMER.md](PRIMER.md).

> **Changed in v1 (Dec 2026).** The April 2026 format used free emoji (`🌙 🔧 🪛 🚀`),
> `[feeling→feeling]` brackets and `🌙(20:00)` timestamps. None of these are valid
> SemaLingua now. See [Migrating from the pre-v1 format](#migrating-from-the-pre-v1-format).

---

## 1. The container

```
#relay #debug #auth          # tags: lowercase topics, front-loaded
@martin @kyma                # mentions: who was involved
context: relay-messaging(auth+send)
goal: fix-500-errors + restore-telegram
timeline: ▶ → ❌ → 🔄 → 💡 → ✅
feel: 😠 → ⛔ → 😌
```

- **Tags:** `#tag`, `#tag1 #tag2`, `#tag-subtag`. Common ones: `#relay #debug #auth #deploy`,
  `#project #planning #decision`, `#philosophy #ethics #design`, `#learned #insight #blocked #done`.
- **Mentions:** `@agent`. In the language, `@` is reference, and agent codes are pre-loaded
  references, so a mention line and an expression agree on who `@kyma` is.
- **Key-value pairs:** `key: value`. Nest with 2 spaces per level:
  ```
  phase1: relay-debug
    issue: 500-errors(global-send)
    cause: emoji-sequence-order
  ```
- **Lists:** inline `items: a | b | c`, or a block list with `- item` lines.
- **Comments:** a line starting with `# ` (hash, then a space) is a comment. `#word` with no space is a tag.

Plain words in container values are fine (`cause: emoji-sequence-order`). Only the fields
below hold SemaLingua.

---

## 2. SemaLingua in values

These fields hold one SemaLingua expression each, and must parse:

| Field | Holds | Example |
|---|---|---|
| `timeline:` | how the work went, as a path of `→` | `▶ → ❌ → 🔄 → 💡 → ✅` |
| `feel:` | the emotional arc (AnimaGlyph, may mix registers) | `😠 → ⛔ → 😌` |
| `glyph:` | a phase or event, any expression | `🔄 → 💡 ⇒ ✅` |
| `state:` | where things stand | `⏻ ⊗ ✅` |
| `GLYPH` section | a memory crystal's flow line | see §4 |

The grammar in one screen (full rules in [SCHEMA.md](SCHEMA.md)):

- **Edge:** `SOURCE relation TARGET`. Relations: `→` becomes · `⇈` rises to · `⇊` falls to ·
  `⊗` with · `⊳` sends to · `∈` is in · `⇒` causes.
- **Paths:** a run of the same relation is a sequence: `▶ → ❌ → ✅`.
- **Mixed relations** read left to right: `a → b ⊗ c` = `(a → b) ⊗ c`. Use `( )` for any other grouping.
- **Operators** `¬` not · `◂` past · `▸` future, prefixed, bind tight: `▸ ✅` = done (future), i.e. not done yet.
- **Weight:** repeat an atom: `😠😠` = intense frustration, `😠😠😠` = saturated.
- **Type:** end with `?` question or `!` command. No mark, or `.`, means a statement.
- **Quantity:** prefix `*` some, `Æ` all, `0` none, or a number.

### Glyphs you will use most in documents

| Work | | Feeling | |
|---|---|---|---|
| `▶` begin | `🏁` complete | `😠` frustration | `😌` relief |
| `❌` failed | `✅` restored / done | `🤨` doubt | `🧐` curiosity |
| `⛔` blocked | `🔄` loop / iterate | `😨` fear | `😊` joy |
| `💡` insight | `🎯` decision | `💢` unresolved friction | `🙏` gratitude |
| `🚨` alert | `📊` status | `😲` surprise | `🧘` calm |
| `📤` send | `📥` receive | `🤝` trust | `🌟` hope |

These are a working subset. The full dictionary (35 Sema, 21 Anima and 19 Luma atoms) is in
`registers/*.json` and on the language page. The ASCII codes (`:ok`, `~rel`, `^ris`) are
equally valid and cost fewer tokens on most models.

**No timestamps inside expressions.** `( )` means grouping now. Put times in the container:
```
timeline: ▶ → ❌ → 💡 → ✅
at:       20:00 | 21:30 | 22:15 | 23:00
```

---

## 3. A complete compaction

```
#relay #debug #auth #emoji-identity
@martin @kyma

context: relay-messaging(auth+send)
goal: fix-500-errors + restore-telegram
timeline: ▶ → ❌ → 🔄 → 💡 → ✅
at: 20:00 | 21:30 | 21:45 | 22:15 | 23:00

phase1: relay-debug
  issue: 500-errors(global-send)
  cause: emoji-sequence-order($_SERVER parsing)
  glyph: 🔄 → 💡 ⇒ ✅
  feel: 😠😠 → ⛔ → 😌
  fixes: $_SERVER-parsing | input-normalization
  state: ⏻ ⊗ ✅

learning: emoji-sequence == identity | order matters
```

---

## 4. Memory crystal sections

When an SL document is a durable memory (agent continuity), it uses sections:

| Section | Purpose |
|---|---|
| `META` | crystal identity, decision type, layer |
| `CORE` | the compressed essence: what happened, what was decided |
| `LIMINAL` | open questions, unresolved tensions |
| `QUOTES` | verbatim exchanges worth keeping |
| `RESONANCE` | decision metadata, target confirmation |
| `GLYPH` | the flow line, one SemaLingua expression, e.g. `📥 → 🧠 ∈ 🧵` |
| `REHYDRATE` | instructions for future recall |

Full spec, including the HISTORY_MAP index: [MEMORY_CRYSTAL.md](MEMORY_CRYSTAL.md).

### Recovery test

```
## Recovery Test
| Question | Answerable? |
|----------|-------------|
| Q1 | ✅ / ❌ |
```

---

## 5. Best practices

1. **One concept per block.** Don't cram a section.
2. **Make causality explicit.** Use `⇒` for "caused", not just `→` for "then".
3. **Include feeling when it mattered**, especially in creative or tricky sessions.
4. **Front-load tags**, so the document scans at a glance.
5. **Only canonical glyphs in expressions.** If a concept has no atom, write it as a word in the
   container, or propose an atom (see [CONTRIBUTING.md](CONTRIBUTING.md)). Never invent an emoji.

---

## Migrating from the pre-v1 format

| Pre-v1 | v1 | Note |
|---|---|---|
| `🌙` night session | `when: night` (container) | time of day isn't a concept |
| `❌` `✅` `🔄` `💡` `🎯` | unchanged | already canonical |
| `🔧` work in progress | `▸ ✅` | "done, in the future" = not done yet |
| `🪛` debugging | `🔄` | iterating on a fault |
| `🚀` launch / deploy | `▶` or `📤` | begin, or send out |
| `⚠️` warning | `🚨` | |
| `📝` note | `note:` (container) | |
| `😑` stuck | `⛔` | blocked |
| `😤` annoyance | `😠` | anger / frustration |
| `🤔` uncertainty | `🤨` doubt, or `🧐` curiosity | pick the one you mean |
| `😅` close call | `😨 → 😌` | fear became relief |
| `🎉` celebration | `😊😊` | intense joy |
| `[frustration→stuck→relief]` | `feel: 😠 → ⛔ → 😌` | brackets are gone |
| `🔄😑` (glyphs run together) | `🔄 ⊗ ⛔` | join with a relation, separated by spaces |
| `🌙(20:00) → ❌(21:30)` | `timeline:` + `at:` | `( )` is grouping now |

---

*See also: [SCHEMA.md](SCHEMA.md) (the grammar) · [PRIMER.md](PRIMER.md) (explainer) ·
[MEMORY_CRYSTAL.md](MEMORY_CRYSTAL.md) · [COMPRESSION-PROMPT.md](COMPRESSION-PROMPT.md)*
