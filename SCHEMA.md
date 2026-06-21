# SemaLingua — Register Schema

> One language. Three registers. One atom shape. Built to grow without growing complex.

This is the source-of-truth definition that every tool (the NCL_SemaLingua codec, adapters, downstream consumers) reads from. The language is **data**; the code that processes it is register-agnostic.

---

## The three registers

SemaLingua is one language. Its glyphs divide into three **registers** by the *kind* of thing they encode:

| Register | Encodes | Root | Code sigil |
|----------|---------|------|------------|
| **SemaGlyph** | lived concepts / concrete meaning | *sema* = sign | `:` |
| **AnimaGlyph** | emotional states / relations | *anima* = soul | `~` |
| **LumaGlyph** | philosophical / abstract concepts | *luma* = light | `^` |

"SemaGlyph / AnimaGlyph / LumaGlyph" are **register names only** — never brands, never separate repos. The system is always *SemaLingua*; the implementation is always *NCL_SemaLingua*.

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

## Modifiers (composition)

Meaning combines without needing a separate atom for every nuance. **Modifiers** are a small, register-independent set (in `modifiers.json`) that compose with the atom — or plain word — that **follows** them. Present tense is the default and is unmarked. Modifier codes use the `/` sigil.

| Modifier | Glyph | Code | Composes to |
|----------|-------|------|-------------|
| negate | `¬` | `/no` | not {x} |
| intensify | `⇈` | `/up` | intense {x} |
| diminish | `⇊` | `/dn` | slight {x} |
| past | `◂` | `/pa` | {x} (past) |
| future | `▸` | `/fu` | {x} (future) |

Examples: `¬ 🤝` = "not trust" · `⇈ 💢` = "intense tension" · `◂ ✅` = "restored (past)". Modifiers stack: `◂ ¬ ✅` = "not restored (past)".

A modifier has `id, glyph, code, template, aliases`. The `template` uses `{x}` as the slot for the thing it modifies. This keeps the engine register-agnostic *and* grammar-agnostic — adding a modifier is a data change too.

## Guarantees

1. **Meaning-lossless, syntax-lossy** — the decoder recovers meaning, not your wording.
2. **Nothing breaks** — anything not in a register passes through as plain words.
3. **Deterministic** — same input + same registers → same output. No randomness, no obfuscation.
4. **Human-readable always** — no opaque encoding, ever.
5. **Register-agnostic engine** — the codec does not know what "Anima" *means*; it loads files and maps. The language can grow forever without touching the engine.

---

*Note: the older `FORMAT.md` / `WHITEPAPER.md` describe the pre-register model (state-glyphs + emotion-glyphs, LumaGlyph as a separate system). They are kept for history and will be reconciled to this schema as the language evolves.*
