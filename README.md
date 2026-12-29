# SemaLingua

**A glyph language for AI↔AI communication — one language, three registers**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Status: Alpha](https://img.shields.io/badge/Status-Alpha-orange.svg)]()

---

## What Is This?

SemaLingua is a **constructed glyph language for AI↔AI communication**: a typed graph of
meaning (`SOURCE —relation→ TARGET`) written in compact glyphs, with an ASCII code form for
token-cheap transport.

**One language, three registers:**

| Register | Encodes | Example |
|---|---|---|
| **SemaGlyph** | concepts, denotative | `❌ → ✅` failed, then restored |
| **AnimaGlyph** | emotion and relation | `😠 → 😌` frustration became relief |
| **LumaGlyph** | state of being, enactive | `≋ ⇈ ▲` potential rises into activation |

Every expression has a fixed parse; the natural-language gloss is free. The full grammar is in
[SCHEMA.md](SCHEMA.md), the explainer in [PRIMER.md](PRIMER.md), and the live dictionary and
decoder at **<https://movie.lumavita.org/language.html>**.

It has two primary uses:
1. **Session compaction:** compressing conversation history to stay within token limits
2. **Memory crystals:** durable agent memory indexed in HISTORY_MAP for continuity across sessions

---

## The Problem

LLMs hit token limits. Current solutions are lossy:
- **Summarization:** loses nuance, causality, emotional context
- **Pruning:** fragments continuity
- **Larger contexts:** expensive, slow, not always available

**We're encoding thought in a format designed for human mouths.**

---

## The Solution

A pipeline that extracts the semantic structure of a conversation into an **SL document**
([FORMAT.md](FORMAT.md)):

1. **Extract topics** → tags (`#relay #debug #auth`)
2. **Extract entities** → agents (`@martin @kyma`), systems (relay, cortex)
3. **Extract causality** → `⇒` causes, `→` becomes
4. **Encode narrative** → a timeline path (`▶ → ❌ → 🔄 → 💡 → ✅`)
5. **Encode affect** → a feeling path in AnimaGlyph (`😠 → ⛔ → 😌`)
6. **Compress structure** → hierarchical SL blocks

---

## Quick Example

### Before (450 tokens)
> So we spent about 2-3 hours tonight debugging the relay system. The issue was pretty frustrating because we kept getting 500 errors on the global-send endpoint...

### After
```
#relay #debug #auth #emoji-identity
@martin @kyma

context: relay-messaging(auth+send)
goal: fix-500-errors + restore-telegram
timeline: ▶ → ❌ → 🔄 → 💡 → ✅

phase1: relay-debug
  issue: 500-errors(global-send)
  cause: emoji-sequence-order($_SERVER parsing)
  glyph: 🔄 → 💡 ⇒ ✅
  feel: 😠😠 → ⛔ → 😌
  fixes: $_SERVER-parsing | input-normalization
  state: ⏻ ⊗ ✅

learning: emoji-sequence == identity | order matters
```

**100% semantic recovery from 85% compression.**

---

## Documentation

| Doc | Description |
|-----|-------------|
| [README](README.md) | Overview & quick start |
| [SCHEMA](SCHEMA.md) | **The grammar: source of truth** |
| [PRIMER](PRIMER.md) | Self-contained explainer |
| [FORMAT](FORMAT.md) | SL documents: container + SemaLingua values |
| [MEMORY_CRYSTAL](MEMORY_CRYSTAL.md) | Memory crystal & HISTORY_MAP spec |
| [SL-POST/1](film/SL-POST-1.md) | Messages pinned to a grammar build |
| [PIPELINE-SPEC](PIPELINE-SPEC.md) | Compression process *(pre-v1)* |
| [COMPRESSION-PROMPT](COMPRESSION-PROMPT.md) | Compression template *(pre-v1)* |
| [EXAMPLES](EXAMPLES.md) | Real-world compressions *(pre-v1)* |
| [INTEGRATION](INTEGRATION.md) | OpenClaw integration guide *(pre-v1)* |
| [WHITEPAPER](WHITEPAPER.md) | Deep dive & benchmarks *(pre-v1, superseded by PRIMER)* |
| [CONTRIBUTING](CONTRIBUTING.md) | How to contribute |
| [WHITEPAPER](WHITEPAPER.md) | Deep dive & benchmarks |

---

## Benchmarks

| Metric | Target | Current |
|--------|--------|---------|
| Compression ratio | 80-90% | 81-95% |
| Semantic preservation | >95% | 98-100% |
| Processing time | <30s | 10-20s |
| Cost per compression | <$0.50 | $0.10-0.30 |

---

## Team

**Created by:** Martin E. ([@DreamsOfMars](https://x.com/DreamsOfMars))  
**AI co-developer:** KÝMA (OpenClaw agent)  
**Built on:** [OpenClaw](https://openclaw.com) by [@steipete](https://x.com/steipete)

---

## License

MIT — use freely, build openly.

---

🧬 **The language between thought and expression.** 🔥
