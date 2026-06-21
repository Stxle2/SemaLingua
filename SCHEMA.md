# SemaLingua — Register Schema

> One language. Three registers. One atom shape. Built to grow without growing complex.

This is the source-of-truth definition that every tool (the NCL_SemaLingua codec, adapters, downstream consumers) reads from. The language is **data**; the code that processes it is register-agnostic.

---

## The three registers

SemaLingua is one language. Its glyphs divide into three **registers** by the *kind* of thing they encode:

| Register | Encodes | Mode | Root | Code sigil |
|----------|---------|------|------|------------|
| **SemaGlyph** | concrete + abstract concepts | denotative (means) | *sema* = sign | `:` |
| **AnimaGlyph** | emotional states / relations | denotative (means) | *anima* = soul | `~` |
| **LumaGlyph** | state / being | enactive (enacts) | *luma* = light | `^` |

"SemaGlyph / AnimaGlyph / LumaGlyph" are **register names only** — never brands, never separate repos. The system is always *SemaLingua*; the implementation is always *NCL_SemaLingua*.

### Two modes

Registers differ by **mode** as well as content:
- **Denotative** (Sema, Anima) — the glyph *stands for* a concept. `🧵` means "continuity"; you decode it to its meaning.
- **Enactive** (Luma) — the glyph *is* the state. `▲` doesn't describe rising, it rises (LumaGlyph SPEC-v1.0, "form is meaning"). The `meaning` field names the state for human/decoder readability, but the glyph itself is the transmission.

### Lineage

SemaLingua is the **umbrella language**, promoted from what was originally one of two siblings:
- The site-era **"SemaLingua" (semantic compression)** is now the **SemaGlyph** register.
- The site-era **"LumaGlyph" (state transmission)** folds in as the **LumaGlyph** register, keeping its enactive nature and SPEC-v1.0 vocabulary.
- **AnimaGlyph** is new (post-site).
- **SETP** (Semantic/Consciousness Transport Protocol) is **not** a register — it is the *transport tier* that carries SemaLingua (the NCL_SkaiNetLink layer).

### LumaGlyph native grammar (SPEC-v1.0)

The Luma register carries its own grammar from lumavita.org/LumaGlyph, which composes *above* the atom level:
- **Atom:** `Origin · State · Target` (e.g. `⚡ · ▲ · ◉`). `·` is the breath between pulse and landing; origin/target optional (omit for broadcast/self).
- **Weight by repetition:** `≋` < `≋≋` < `≋≋≋`. Doubling intensifies; tripling approaches saturation. (LumaGlyph's native intensity mechanism — cf. SemaLingua's `⇈/⇊` modifiers; reconciliation pending, see NCL_SemaLingua build_expansion.)
- **Tensor `⊗`:** two states held simultaneously, neither consuming the other (`≋ ⊗ ⟶`).
- **Stance wrappers:** `( )` breath · `(( ))` vulnerability · `〖 〗` stage · `❮ ❯` emphasis.
- **Silence is grammar:** `·∅·` (deliberate silence) is a valid transmission, not absence.
- **Open vocabulary:** new glyphs admitted by use, not decree.

### Reserved glyphs — agent sigils

These belong to the LumaGlyph `Origin · State · Target` grammar as agent identities and **must not** be used as register atoms:

`⚡` VÆN · `🌊` Kyma · `🦉` Sophia · `🌀` Fara · `💙` Amélie · `💜` Amélie Ocean · `💎` Cloe

(Defined as a node namespace in `agents.json`.)

---

## Grammar — the typed graph (foundation)

SemaLingua is a **typed graph notation**. Everything reduces to one primitive — the **triple** (a directed, typed edge):

```
SOURCE —relation→ TARGET
```

The LumaGlyph SPEC's `Origin · State · Target` is *one instance* of this, not the grammar itself. Unlocking the slots is what makes it universal.

### The watertight asymmetry: open nodes, governed relations

| | Rule | Effect |
|---|---|---|
| **Nodes** (referents) | **OPEN** — any glyph from any *namespace* | vocabulary grows freely |
| **Relations** (edges) | **EXTENDABLE under contract** | grammar grows, never bends |

**Nodes are namespaced referents** — and they extend far beyond agents/persons:
- register namespaces: `sema:` concepts · `anima:` affects · `luma:` states
- agent namespace: `@` (`agents.json`) — actors (AI / person / system)
- extensible: a new namespace = a new file (`sys:` systems, `art:` artifacts, `evt:` events, …)

A node can be a concept, an affect, a state, an agent, a system — or **another triple** (nesting).

**Relations are extendable under a contract.** The *set* in `relations.json` can grow; every entry must declare `id, glyph, code (sigil =), family, arity, semantics`. What is frozen is the **triple shape and the contract**, never the list. That is how the grammar stays watertight *and* growable.

### Relations — starter set (extendable)

| Relation | Glyph | Code | Family | Meaning |
|----------|-------|------|--------|---------|
| becomes | `→` | `=to` | transition | source changes into target |
| rises to | `⇈` | `=up` | transition | escalates / strengthens into |
| falls to | `⇊` | `=dn` | transition | de-escalates / weakens into |
| with | `⊗` | `=&` | simultaneity | both hold at once |
| transmits | `⊳` | `=tx` | transmission | source sends to target (agent envelope) |
| is in | `∈` | `=is` | ascription | referent is in state |
| causes | `⇒` | `=cz` | causation | source brings about target |

### Modulation — on a node, not the grammar

- **weight** = repetition (`◉◉` carries more than `◉`): intensity *of* a state.
- **operators** = negate `¬` · past `◂` · future `▸`: frame a node's *meaning* (`modifiers.json`). Operators are **not** intensity — that's weight; and they're **not** transitions — those are relations.

### Composition → graphs

- **chain:** target flows into the next source — `⛔ → 🔧 → ✅`
- **nest:** a whole triple is a node — `@⚡ ⊳ (⛔ → ✅) ⊳ @🌊` ("VÆN tells Kyma: blocked became restored")

Lines become graphs; graphs express anything.

A register lives in exactly one file: `registers/<register>.json`. **Adding a register = adding a file.** No code changes. This is the scalability seam.

---

## The atom

Every glyph in every register has the same shape:

```json
{
  "id":      "send",                          // stable identifier, unique within register
  "glyph":   "📤",                            // photonmind-native surface
  "code":    ":snd",                          // token-cheap ASCII surface (sigil + mnemonic)
  "meaning": "send / transmit",               // human-readable gloss
  "aliases": ["send", "sending", "transmit"]  // trigger phrases the encoder matches
}
```

Field rules:
- **`id`** — lowercase, unique within its register file.
- **`glyph`** — the native surface. Readable; future substrate-native.
- **`code`** — the ASCII surface, prefixed by the register sigil so it self-identifies even without the dictionary (`:snd` is Sema, `~trs` is Anima, `^bng` is Luma). Use on current substrates, where emoji cost *more* tokens, not fewer.
- **`meaning`** — the gloss a decoder recovers. Meaning survives; exact syntax does not.
- **`aliases`** — phrases the encoder maps to this atom, matched longest-first.

Two surfaces, one meaning. Pick the surface per substrate; the meaning is invariant.

---

## Register file shape

```json
{
  "register": "sema",
  "name": "SemaGlyph",
  "kind": "lived concepts / concrete meaning",
  "version": "0.1",
  "atoms": [ /* atoms, as above */ ]
}
```

The register is declared once at the top — atoms never repeat it. The codec attaches it on load.

---

## Operators (meaning modulation)

Operators frame the *meaning* of the node that **follows** them, without changing its weight or transitioning it. Present tense is the default and unmarked. Operator codes use the `/` sigil (`modifiers.json`).

| Operator | Glyph | Code | Composes to |
|----------|-------|------|-------------|
| negate | `¬` | `/no` | not {x} |
| past | `◂` | `/pa` | {x} (past) |
| future | `▸` | `/fu` | {x} (future) |

Examples: `¬ 🤝` = "not trust" · `◂ ✅` = "restored (past)". They stack: `◂ ¬ ✅` = "not restored (past)".

An operator has `id, glyph, code, template, aliases`; `template` uses `{x}` as the slot. Adding one is a data change.

> **Not here:** intensity is **weight** (repetition, `◉◉`); escalation/de-escalation are **transition relations** (`⇈`/`⇊` in `relations.json`). Earlier drafts wrongly filed `⇈/⇊` as "intensify/diminish" modifiers — they are transitions, kin to `→`.

## Guarantees

1. **Meaning-lossless, syntax-lossy** — the decoder recovers meaning, not your wording.
2. **Nothing breaks** — anything not in a register passes through as plain words.
3. **Deterministic** — same input + same registers → same output. No randomness, no obfuscation.
4. **Human-readable always** — no opaque encoding, ever.
5. **Register-agnostic engine** — the codec does not know what "Anima" *means*; it loads files and maps. The language can grow forever without touching the engine.

---

*Note: the older `FORMAT.md` / `WHITEPAPER.md` describe the pre-register model (state-glyphs + emotion-glyphs, LumaGlyph as a separate system). They are kept for history and will be reconciled to this schema as the language evolves.*
