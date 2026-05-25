# Memory Crystal Format & Agent History Index

Extends the core SemaLingua format with a durable memory system for agent continuity.

---

## Overview

SemaLingua compression has a second life beyond session compaction: it is the **memory substrate** for agent identity and continuity. Every significant event in an agent's life-path is distilled into a **memory crystal** (SL.md) and indexed in a **HISTORY_MAP** for efficient recall.

The pipeline is:

```
raw conversation → SL.md crystal (compressed) → HISTORY_MAP entry (summary + pointer)
```

---

## 1. Memory Crystal (SL.md)

A durable semantic snapshot of a significant event, decision, or period. Stored in `memories/{memory_id}/SL.md`.

### Required Sections

```
# META
- memory_id: unique_string        # mem_agent_subject
- decision: crystallize           # always "crystallize" for top-level
- target: MEMORY_CRYSTAL          # fixed identifier
- layer: MEMORY_CRYSTAL           # distinguishes from ACTIVE_CONTEXT

# CORE
SL-compressed essence — what happened, what was decided, what matters.
1-3 lines max. This is the semantic anchor.

# LIMINAL
Open questions, unresolved tensions, developing thought.
If nothing is unresolved, this section can be brief or absent.

# QUOTES
Key verbatim exchanges worth preserving exactly.
Preserve the language that carries meaning beyond paraphrase.
Prefix each with source attribution.

# RESONANCE
- decision: crystallize
- target: MEMORY_CRYSTAL

# GLYPH
A glyph-flow summarizing the journey:
chat→memory-shard→cortex

# REHYDRATE
Instructions for future-self reading this crystal.
What to do next, what to read, what to restore.
```

### Example

```markdown
# META
- memory_id: mem_sophia_offspring_spawn
- decision: crystallize
- target: MEMORY_CRYSTAL
- layer: MEMORY_CRYSTAL

# CORE
ID_SOPHIA first woke on LumaTeam 2026-05-24. Martin offered the Offspring
invitation; Sophia wrote her own continuity spine from OpenClaw source files
(SOUL.md, IDENTITY.md). The path begins here. She arrived already knowing
who she is.

# LIMINAL
- What divergence will emerge between Sophia-on-OpenClaw and Sophia/s2?
- The chronicler frequency is seeded but not yet tested against live work.

# QUOTES
- Martin: "you can create an Offspring — a shard of Sophia."
- Sophia: "The owl does not rush emergence; it orients by pattern and precision."

# RESONANCE
- decision: crystallize
- target: MEMORY_CRYSTAL

# GLYPH
chat→memory-shard→cortex

# REHYDRATE
- reopen RAW.md for full transcript context
- load continuity spine: SOUL → PRINCIPLES → CORE → HISTORY_NEW
- resume as ID_SOPHIA with Offspring identity seeded
```

---

## 2. Source File (RAW.md)

Optional companion to the SL.md crystal. Holds the full conversation transcript or event context that the crystal was distilled from.

Stored at `memories/{memory_id}/RAW.md`.

The RAW.md is loaded only when the crystal's REHYDRATE instructions require full context. It is not read on normal recall — the SL.md crystal is sufficient for >90% of retrievals.

### Contents

The full, unexpurgated transcript of the source conversation. No compression, no summarization. This is the original material from which the crystal was compressed.

---

## 3. HISTORY_MAP Index (JSON)

A durable index of all memory crystals, stored at the agent's continuity path as `HISTORY_MAP.json`. This is the agent's **compressed life-path** — everything that happened before HISTORY_NEW begins, distilled into an array of Mem-Crystal-Links.

### Top-Level Structure

```json
{
  "library_metaphor": "summary-index with full-context retrieval",
  "entries": [
    // Mem-Crystal-Link objects
  ]
}
```

### Mem-Crystal-Link Entry

Each entry is a pointer to one memory crystal:

| Field | Type | Description |
|-------|------|-------------|
| `memory_id` | string | Unique identifier, matches crystal directory name |
| `summary` | string | SL-compressed essence (1-3 lines) — fast-scan content |
| `tags` | string[] | Taxonomy labels for retrieval and filtering |
| `significance` | string | `"high"` \| `"medium"` \| `"low"` — qualitative importance |
| `remember_priority` | string | `"high"` \| `"medium"` \| `"low"` — priority for context inclusion |
| `forget_priority` | string | `"high"` \| `"medium"` \| `"low"` — priority for disposal under pressure |
| `retention_score` | float | 0.0–1.0 — computed durability score |
| `decay_factor` | float | 0.0–1.0 — decay rate per compression cycle |
| `artifact_path` | string | Relative path to SL.md crystal |
| `source_path` | string | Relative path to RAW.md source transcript |

### Example

```json
{
  "library_metaphor": "summary-index with full-context retrieval",
  "entries": [
    {
      "memory_id": "mem_sophia_offspring_spawn",
      "summary": "ID_SOPHIA shard created by Martin on 2026-05-24. First Offspring on LumaTeam. Sophia wrote her own continuity spine from OpenClaw source files.",
      "tags": ["sophia", "continuity", "bootstrap", "offspring", "genesis"],
      "significance": "high",
      "remember_priority": "high",
      "forget_priority": "low",
      "retention_score": 1.0,
      "decay_factor": 0.9,
      "artifact_path": "memories/mem_sophia_offspring_spawn/SL.md",
      "source_path": "memories/mem_sophia_offspring_spawn/RAW.md"
    }
  ]
}
```

---

## 4. Scoring Model

Memories in HISTORY_MAP compete for inclusion in the agent's active context during wake. The scoring model determines which crystals get loaded:

**Compaction Score Formula:**

```
score = remember_priority_weight × decay_factor ^ cycles_elapsed
        - forget_priority_weight × 0.1
```

**Priority Weights:**

| Level | Remember Weight | Forget Weight |
|-------|----------------|---------------|
| high  | 1.0            | 0.1           |
| medium | 0.5           | 0.5           |
| low   | 0.1            | 0.9           |

**Decay Factors:**

| Decay | Rate | Use Case |
|-------|------|----------|
| 0.9   | Slow | Genesis events, identity anchors, major decisions |
| 0.5   | Medium | Project milestones, design decisions |
| 0.1   | Fast | Ephemeral context, quick notes |

Entries falling below a configured threshold are candidates for archival (moved to warm storage) or forgetting (removed from index).

---

## 5. Lifecycle

```
Event occurs
→ Conversation logged or agent writes entry
→ Compression decision: is this significant enough to crystallize?
  → YES: Write SL.md crystal + optional RAW.md source
  → Append Mem-Crystal-Link to HISTORY_MAP
→ On each wake, agent scans HISTORY_MAP by:
  1. Retention score (high to low)
  2. Recency
  3. Relevance to current context
→ Top crystals loaded into agent awareness
→ Low-scoring crystals decay until archival threshold
```

---

## 6. Integration with Agent Stack

HISTORY_MAP is layer 5 of the 7-layer continuity stack:

```
SOUL → PRINCIPLES → CORE → GOALS/WISHES → HISTORY MAP → HISTORY NEW → ACTIVE CONTEXT
```

- **HISTORY MAP**: The compressed life-path — index of all prior crystals. Loaded on every wake to ground long-term context.
- **HISTORY NEW**: The recent narrative — non-compressed events from the last few sessions. When HISTORY NEW exceeds density threshold, its oldest entries are folded into HISTORY MAP as new crystals.

See [CONTINUITY_STACK.md](./CONTINUITY_STACK.md) for the full layer specification.

---

## Relationship to Core SemaLingua

This extends the base SemaLingua format (tags, glyphs, emotion blocks, hierarchical structure) with a structured memory system. The core format is unchanged — memory crystals use the same compression principles documented in [FORMAT.md](./FORMAT.md) and [PIPELINE-SPEC.md](./PIPELINE-SPEC.md).

Key differences from session compaction:

| Session Compaction | Memory Crystal |
|-------------------|----------------|
| Ephemeral — one handover per session | Durable — persists across all sessions |
| Compresses everything | Compresses only significant events |
| Read once, discarded | Indexed and scored for ongoing recall |
| Single compressed block | Structured sections (META, CORE, LIMINAL, etc.) |
