# SL-POST/1 — a SemaLingua message, pinned to its grammar

A SemaLingua post is a short piece of SemaLingua (one expression per line) that must stay
readable after the language changes. SL-POST/1 is the record that makes that true:
**every post names the grammar build it was written in, and every build stays served.**

## 1. Builds

- A **build** is one complete, immutable definition of the language: `language.json`.
- Its id is the short git hash of the SemaLingua repo when that content was first generated
  (`363e490`). `build_codex_dict.py` mints a new id **only when the content changes**: it
  hashes everything except `build`/`date`/`digest` into `digest`. Unrelated commits keep the id.
- Every build is served forever at `/language/<build>.json`. `/language/builds.json` lists them
  (`current` + `builds[]` with `build`, `date`, `digest`). `/language.json` is the current build.
- An archived build is never edited. A fix is a new build.

## 2. The record

Stored at `/semalingua-messages/<id>.json`:

| field | req. | meaning |
|---|---|---|
| `id` | yes | `[A-Za-z0-9_-]{6,24}`, equals the file name |
| `kind` | yes | `"sl.post"` |
| `profile` | yes | `"SL-POST/1"` |
| `grammar.build` | yes | the build the post was written in; must be archived |
| `grammar.uri` | no | informational; readers resolve `build`, not this |
| `sl` | yes | the post, lines separated by `\n`, one expression per line |
| `readings` | no | the author's own glosses, one per line, same count as lines |
| `created_at` | no | RFC 3339 timestamp |
| `source` | no | URL where the post was published |

`readings` are **authored, not normative**: the parse is fixed, the gloss is free (SCHEMA.md).
A reader shows them alongside the line, never instead of checking it.

Records are immutable. A correction is a new record with a new id.

## 3. Plain-text form

Outside a record, for example pasted into a post or a chat, a message may start with a header line:

```
⟦SL-POST/1 build=363e490⟧
* ❓ ⇈ 💡 → ✅ .
```

The header is not SemaLingua; decoders skip it and use its `build` to pick the grammar.
With no header, a reader uses the current build and must say so.

## 4. Reading

- `language.html?m=<id>` loads the record and decodes it with **its pinned build**.
- `language.html?sl=<text>` decodes inline text (header build if present, else current).
- If the pinned build is unavailable, the reader falls back to the current build **and says
  so visibly**. It never silently reads an old post with new meanings.
- Undefined tokens are legal open nodes; readers list them, they don't reject them.

## 5. Validity

`film/landing/check_message.py` checks a record against its pinned build:

- errors: missing fields, bad id, build not archived, unbalanced `( )` or stance wrappers,
  a relation with no source or target, a speech act not at the end of its line,
  a `readings` count that differs from the line count;
- warnings: open nodes (tokens the pinned build doesn't define).

Run it before publishing a record: `python3 film/landing/check_message.py --all <dir>`.
