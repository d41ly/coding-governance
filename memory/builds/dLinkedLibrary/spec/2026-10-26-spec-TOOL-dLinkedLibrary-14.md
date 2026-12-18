# TOOL-dLinkedLibrary-14 — the code reader: `gov map code`, and `gov code show`, `callers`, `tests` and `where`, `git grep` its floor

**Status:** CLOSED · rev-6 · 2026-12-07 · node d · Tier-2 · base 5fede642 · streams tooling · order 17 · advances TOOL-dLinkedLibrary-26

**Carries:** cl-dClosedLoop-0251@0412688a whole

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-c.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-c.md) | research | TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-1 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-27-build-TOOL-dLinkedLibrary-14-deviation-141.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-14-deviation-141.md) | deviation | — |
| [2026-10-28-build-TOOL-dLinkedLibrary-14-deviation-142.md](../build/2026-10-28-build-TOOL-dLinkedLibrary-14-deviation-142.md) | deviation | — |
| [2026-12-07-build-TOOL-dLinkedLibrary-14-acceptance-ledger.md](../build/2026-12-07-build-TOOL-dLinkedLibrary-14-acceptance-ledger.md) | journal | — |
| [2026-12-07-build-TOOL-dLinkedLibrary-14-deviation-1022.md](../build/2026-12-07-build-TOOL-dLinkedLibrary-14-deviation-1022.md) | deviation | — |
| [2026-12-07-build-TOOL-dLinkedLibrary-14-widen-18.md](../build/2026-12-07-build-TOOL-dLinkedLibrary-14-widen-18.md) | widen | — |
| [2026-12-07-build-TOOL-dLinkedLibrary-14-widen-19.md](../build/2026-12-07-build-TOOL-dLinkedLibrary-14-widen-19.md) | widen | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-14-widen-35.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-14-widen-35.md) | widen | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-112 TOOL-dLinkedLibrary-113 TOOL-dLinkedLibrary-114 TOOL-dLinkedLibrary-115 TOOL-dLinkedLibrary-116 TOOL-dLinkedLibrary-117 |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-74 |
| [2026-12-03-prompt-TOOL-dLinkedLibrary-14-1-prompt-writer.md](../prompts/2026-12-03-prompt-TOOL-dLinkedLibrary-14-1-prompt-writer.md) | log | — |
| [2026-12-03-prompt-TOOL-dLinkedLibrary-14-2-spec-writer.md](../prompts/2026-12-03-prompt-TOOL-dLinkedLibrary-14-2-spec-writer.md) | log | — |
| [2026-12-03-prompt-TOOL-dLinkedLibrary-14-3-prompt-writer.md](../prompts/2026-12-03-prompt-TOOL-dLinkedLibrary-14-3-prompt-writer.md) | log | — |
| [2026-12-03-prompt-TOOL-dLinkedLibrary-14-4-spec-writer.md](../prompts/2026-12-03-prompt-TOOL-dLinkedLibrary-14-4-spec-writer.md) | log | — |
| [2026-12-03-prompt-TOOL-dLinkedLibrary-14-reground-brief.md](../prompts/2026-12-03-prompt-TOOL-dLinkedLibrary-14-reground-brief.md) | journal | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-14-1-prompt-writer.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-14-1-prompt-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-14-2-spec-writer.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-14-2-spec-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-14-3-prompt-writer.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-14-3-prompt-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-14-4-spec-writer.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-14-4-spec-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-14-alignment-brief.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-14-alignment-brief.md) | journal | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-14-build-brief.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-14-build-brief.md) | journal | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-14-handoff-brief.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-14-handoff-brief.md) | journal | — |
| [2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md](../reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |

<!-- /gen:spec-records -->

## 1. Goal

The core `code` record holds every definition, range, call and test edge, and nothing reads it for
an agent. The research's spec writer made 80 code lookups and its builder 45, each a text search or
a file read
(`memory/builds/dClosedLoop/build/2026-10-18-build-PLAY-dClosedLoop-1-research-code-orientation.md@5edb57a1c008:45`
and its line 46, night pass point 3). This unit gives the record its readers: `gov map code`, the
level-1 view of the code namespace by kit, and `gov code show`, `callers`, `tests` and `where`, the
level-2 views of one definition, with `git grep` the engine of `where` and the floor every other verb
falls back to for a language with no extractor. No level-0 map exists at HEAD: TOOL-dTotalRecall-14
is DEFERRED on TOOL-dTotalRecall-17's `lose` verdict, so `gov map code` is carried by `gov_code.py map`
alone (section 8 F1's `lose` branch).

## 2. Scope (IN)

The record is TOOL-dTotalRecall-8's, landed in the playbook-render kit.
`tools/playbook/code_record.py#derive_code_record` (`root`, `tree="HEAD"`, a keyword `ceiling`)
answers the cached text where the index holds one at this version, derives it otherwise, and returns
a `tools/playbook/code_record.py#CodeRecord`. This unit reads four of its attributes:

| Attribute | One row | Read by |
|---|---|---|
| `code_row` | `(path, key, kind, name, line, end_line, hash)` per definition; `key` is `<path>::<qualified name>`, `name` the qualified name, `kind` `function` or `class` | `tools/playbook/code_record.py#parse_code_record`, from the text |
| `code_file` | `(path, blob, lang, kit, test, skipped)` per tracked path; `lang` is "" for a file no extractor reads, `kit` the nearest directory below the root holding a `kit.toml` or "" | `tools/playbook/code_record.py#read_code_inputs` and `tools/playbook/code_record.py#derive_kit`, from the listing |
| `code_edge` | `(src, dst, type, line)`; `calls` and `mention` per call site, `tests` beside each `calls` or `invokes` out of a test file, `invokes` and `registers` at line 0 | `tools/playbook/code_record.py#resolve_calls`, from the facts |
| `code_meta` | a dict of `extractors`, `languages`, `ambiguous` and `degraded` | the text's header line, or the config cells on a degraded record |

A `mention` edge's `dst` is the call's last name segment, not a key. In Python it is a call whose last
segment some definition of the tree carries and which `resolve_calls` cannot bind, and in shell or
JavaScript a call in a language past `AMBIGUOUS_SHARE`. The record never sees an `eval` body: the
module docstring of `tools/playbook/code_record.py` lists it under "WHAT IT DOES NOT SEE".

A degraded record carries `degraded` set to `time ceiling` and an empty text, which `parse_code_record`
refuses, so `code_row` and `code_edge` are read only once `code_meta`'s `degraded` is empty, as
`tools/memory-tree/annotations.py#read_code_rows` already reads them. Only a derivation checks the
`ceiling`: a cached text is answered whatever the `ceiling` passed. The `languages` cell is
`python,shell,javascript`, with `,ctags` appended under a ctags value
(`tools/playbook/code_record.py#read_code_config`), and TOOL-dLinkedLibrary-21 S5 appends one
`none:<ext>` entry for each extension the tree holds that no extractor reads. A degraded record keeps
the config's cell, which holds no `none:` entry.

The same module's `neighbourhood` verb (`tools/playbook/code_record.py#print_neighbourhood`,
TOOL-dTotalRecall-8 S14) prints def, caller, callee, test and sibling rows seeded by a path, and no
mention; this unit's verbs are seeded by one definition.

The reader's home is section 8 F3's (a): `tools/playbook/gov_code.py`, beside `code_record.py`. The
playbook-render kit ships every file under its directory (`tools/playbook/kit.toml`, its one `files`
row's `include`), and `code_record.py` imports `tag_index` from its own directory on `sys.path`; the
reader imports `code_record` the same way, so no `requires_if` row moves.

TOOL-dTotalRecall-14 is DEFERRED on TOOL-dTotalRecall-17's `lose` verdict
(`memory/builds/dTotalRecall/build/2026-11-23-build-TOOL-dTotalRecall-17-map-replay-verdict.md`), so
no `gov_map.py` is tracked, `tools/playbook/tag_index.py#REGISTRY_FIELDS` holds no `map` field, and
`tools/playbook/namespaces.toml` registers no `code` namespace. This unit re-specs none of them.

- **S1** — The reader, `tools/playbook/gov_code.py`, standing in for `gov code` (shared interface
  I17). Every verb reads the record through `tools/playbook/code_record.py#derive_code_record` at
  HEAD under the default `CODE_RUN_CEILING`, never through SQL of its own, and resolves a target as
  section 4 "Targets" says. Exit 0 when it prints a finding, and 1 printing `none — <target>` when
  the record holds nothing for it. Exit 2 on a refusal, one `gov-code: refused · <why>` line on
  standard error: a `CodeRecordError` or a `tools/playbook/policy_value.py#PolicyRefused` the record
  raises, a malformed target, or an ambiguous target for a verb that needs one. Observed by AC1 to
  AC5.
- **S2** — `gov_code.py show <target>`: one line per definition the target resolves to,
  `<key> · <kind> · <path>:<line>-<end_line> · hash <the hash's first 8 hex>`, `<kind>` being
  `code_row`'s `function` or `class`. A file target lists every definition of that file ordered by
  `line`. Observed by AC1 and AC3.
- **S3** — `gov_code.py callers <target>`: one `calls — <src key> · <src path>:<line>` line per
  `calls` edge whose `dst` is the target's key, then one `mentions — <src path>:<line> · <name>` line
  per `mention` edge whose `dst` equals the key's last name segment. The two stay apart because a
  mention is unresolved. Observed by AC2.
- **S4** — `gov_code.py tests <target>`: one `tests — <test path>:<line> · <src key>` line per
  `tests` edge into the target's key. Observed by AC3.
- **S5** — `gov_code.py where <word> [-- <pathspec>…]`: one `<path> · <n>` line per tracked file
  holding the word as a whole word, `<n>` its matches, from one call of `scan_words` (S7). It reads no
  record, so it answers for every language and for the population hunts no record answers.
  Observed by AC4.
- **S6** — The floor. Before it reads a row, a verb reads `code_meta`. When `degraded` is set,
  `show`, `callers` and `tests` print `degraded — <degraded> · gov code where <name>` and then
  `where`'s lines for `<name>`. When the target's path ends `.<ext>` and `code_meta`'s `languages`,
  split on commas, holds `none:<ext>` (TOOL-dLinkedLibrary-21 S5), they print `not extracted for
  <ext> · gov code where <name>` and the same lines. `<name>` is the target's last name segment, or
  for a path target its file name less the extension. The floor exits 0 when `where` finds the word
  and 1 when it does not. Observed by AC5.
- **S7** — The `git grep` primitive, `scan_words(root, words, pathspecs)`, lifted at its second
  instance from `tools/drift-audit/drift_report.py#build_open_asks_cited_by_source`: one
  `git -C <root> grep -o -z -w -F -f - -- <pathspecs>` call with the words on stdin. It returns
  `(hits, None)` with `hits` mapping each matched word to `{path: count}`, `({}, None)` on git's
  exit 1, and `(None, <git's last stderr line>)` on any exit above 1. Its canonical block
  `# >>> scan_words_py` … `# <<< scan_words_py` sits in `tools/lib/scan_words.py`.
  `tools/playbook/gov_code.py` and `tools/drift-audit/drift_report.py` each carry it inline, held by
  a new `PARITY_ROWS` row `scan_words_py` of `tools/lib/resolve-python.test.sh`. Drift's signal calls
  its copy and reads each word's paths where it read its set of citing paths, its verdict unchanged.
  Observed by AC4 and AC7.
- **S8** — `gov map code`. `render_code_map(record, kit=None)` in `tools/playbook/gov_code.py` renders
  the code namespace at level 1. A kit is `code_file`'s `kit` cell, and the code files under no kit
  are counted as the kit `-` (section 8 F4). With no kit it prints one line per kit, sorted,
  `- code.<kit> — <files> files · <definitions> definitions · gov map code.<kit>`. `<files>` counts
  the kit's `code_file` rows with a non-empty `lang` and an empty `skipped`, and `<definitions>` its
  `code_row` rows. With a kit it prints one line per definition of that kit,
  `- <key> · <calls> calls, <tests> tests`, counting the `calls` and `tests` edges into that key. It
  prints through `gov_code.py map [<kit>]` and through nothing else: section 8 F1's `lose` branch is
  the fact at HEAD, so this unit builds no `gov_map.py code` form, no namespace-row `map` or `render`
  field and no `code` namespace row. The pass records the `gov map code` spelling carried by
  `gov_code.py map` alone as a deviation from cl-dClosedLoop-0251, as F1 says. Observed by AC6.
- **S9** — The fixture, `python tools/playbook/gov_code.py --fixture --plant <case>`, its plants run
  together by `gov_code.py --selftest`. Each plant builds a scratch repository through
  `tools/playbook/gov_tag.py#build_scratch_dir` and `tools/playbook/gov_tag.py#write_commit`, as
  `tools/playbook/code_record.py#run_selftest` builds its own. The repository holds `a.py`, a
  function `f` and a class `Base` with the methods `g` and `h`; `b.py`, whose `main(obj)` calls `f`
  through `from a import f` and calls `obj.h()`, which the record keeps as a `mention` of `h`;
  `test_a.py`, whose `test_f` calls `f`; `x.go`, defining `Run` under the default `builtin`; and the
  kit `kx/`, holding a `kit.toml` and `kx/k.py`. The `floor` plant's degraded case calls `callers` in
  process at a `ceiling` of zero, over a scratch repository whose record no run has cached. The plants
  are section 6's. Observed by AC1 to AC6.
- **S10** — The page `help/code.md`: the five verbs, their line grammar, the floor and when it
  fires, and `gov_code.py map`. Each verb the page shows as a command has one `[[usage]]` row in
  `tools/govkit/usage.toml`, `script:{prefix}/playbook/gov_code.py#<verb>` with its `entry` and
  `verb`, and the page carries that row's one anchor, `<!-- usage: script:tools/playbook/gov_code.py#<verb> <fp8> -->`,
  `<fp8>` read from `py -3.15 tools/govkit/docs_leg.py --fingerprints` once the rows are written. The
  page anchors no `policy:` key: it links `reference/policy.md#memorycode-languages` where it names
  `memory.code-languages`, and `code-languages.md` (TOOL-dLinkedLibrary-21 S8) for `none:<ext>`,
  because `tools/govkit/docs_leg.py#read_docs_state` refuses a member anchored twice (TWICE).
  `help/README.md` links the page, and `tools/playbook/README.md`'s section "The code record" gains
  one paragraph naming `gov_code.py` and pointing at `help/code.md`. Observed by AC8.

## 3. Non-goals (OUT)

- The `code` record, its derivation, freshness and bounds: TOOL-dTotalRecall-8's.
- The `none:<ext>` entry and how it is collected: TOOL-dLinkedLibrary-21 S5's; this unit reads it.
- The level-0 map, its counted `code` line, its budget and its cache: TOOL-dTotalRecall-14's,
  DEFERRED and unbuilt at HEAD; this unit renders level 1 and level 2 only.
- A purpose on `show`'s line: TOOL-dLinkedLibrary-15 adds it.
- The per-item `code` slot and `memory.code-budget`: dBoundRoles'; TOOL-dLinkedLibrary-16 renders a
  slot for its replay only.
- Ranking `where`'s hits or reading a regular expression: `-F -w` over literal words is the floor
  the research measured
  (`memory/builds/dClosedLoop/build/2026-10-18-build-PLAY-dClosedLoop-1-research-code-orientation.md@5edb57a1c008:63`),
  and a pattern search stays the shell's.
- A `gov` command: no `gov` CLI exists at base, and each `gov_*.py` stand-in is the form a later
  front door dispatches to.
- Every `KIT_*_VERSION` constant and `gov:kit` marker: the lander mints them at landing.
- The codebase map's generated symbol index: it is declared in no Files touched; the pass runs its
  generator and stages what that rewrites.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-21` — the per-language entry `none:<ext>` its S5 appends to `code_meta`'s `languages`, beside `degraded`: the two record states in which S6 prints the floor and runs `where`
- **hands-off** `TOOL-dLinkedLibrary-15` — `tools/playbook/gov_code.py`, whose `show` line gains the definition's purpose and its pending state
- **hands-off** `TOOL-dLinkedLibrary-16` — `tools/playbook/gov_code.py` in the playbook-render kit, beside the `tools/playbook/code_record.py#print_neighbourhood` that unit 16's S3 renders the replay's slot from; that unit calls none of `derive_callers`, `derive_callees` and `derive_tests`, and this bullet stands as the pair of the consumes-from bullet it keeps for the edge alone
- **hands-off** `TOOL-dLinkedLibrary-2` — `tools/playbook/gov_code.py`, whose `callers` verb gives the house index each listed symbol's caller files
- **consumes-from** external — TOOL-dTotalRecall-8 S2 to S7 and S9, the record, landed in the playbook-render kit as `tools/playbook/code_record.py`; nothing of TOOL-dTotalRecall-14, which is DEFERRED on the `lose` verdict
- **hands-off** `TOOL-dLinkedLibrary-46` — `tools/playbook/gov_code.py --selftest`, which unit 46's aggregate `tools/playbook/code_record.py --selftest` runs under the landed `playbook render selftest` leg; this unit's ledger names it for the arm line (id 49)
- **hands-off** `TOOL-dLinkedLibrary-52` — `scan_words`, the primitive its rev-5 spec calls `grep_words`, and `show`, which unit 52 guards (ids 71, 72)

## 4. Design

### Evidence

- No code reader exists at base beside the record's own `neighbourhood`: the codebase map's symbol
  index holds id, kind and file only (`tools/codebase-map/map_lib.py#render_symbols_json`), and
  `tools/codebase-map/map_lib.py#python_symbols` reads public module-level names. No caller index is
  committed (scout C, re-verified at the run branch's head).
- The batched donor `tools/drift-audit/drift_report.py#build_open_asks_cited_by_source` runs
  `git grep -o -z -w -F -f -` with the ids on stdin. It reads exit 1 as no match and anything above
  it as git failing. Two other `git grep` calls answer other questions and stay as they are:
  `tools/codebase-map/map_lib.py#_scan_install_sites`, an `-E` marker scan, and
  `tools/branch-reconcile/branch_reconcile.py#check_row_on_default`, `-F -h` over one row at the
  default ref.
- The research's verdict on candidate C: it "loses as the caller source", and "survives as the
  floor", each figure PINNED at
  `memory/builds/dClosedLoop/build/2026-10-18-build-PLAY-dClosedLoop-1-research-code-orientation.md@5edb57a1c008:94`.
- `python tools/lexicon/lexicon.py --suggest grep_words --as py.function` refuses the verb `grep`,
  which the declared verbs do not hold, and answers OK for `scan_words`, `resolve_target`,
  `derive_callers`, `derive_callees`, `derive_tests` and `render_code_map`.
- `tools/lib/resolve-python.test.sh`'s `PARITY_ROWS` is a static table of
  `<stem>|<canonical>|<excluded prefix>` rows, so the new row is an edit to that file. Its copy scan
  is a `git grep -l -E` for the stem's opening marker over `*.sh`, `*.py` and `*.js`, so it finds the
  copies in `tools/playbook/gov_code.py` and `tools/drift-audit/drift_report.py` with no further
  edit. No `ARMS_FLOORS` entry of `.memory-tree.conf` names that suite.
- `tools/govkit/docs_leg.py#check_page_command` reads a command a page shows in a `bash`, `sh` or
  `console` fence or a `python` code span, and an entry with no `[[usage]]` row is `UNROWED`;
  `tools/govkit/usage.toml` holds no `gov_code.py` row at the run branch's head.

### Targets

| Target | Resolves to |
|---|---|
| `<path>::<qualified name>` | that definition key |
| `<path>`, a path `code_file` holds | every definition of that file, for `show`; a refusal for `callers` and `tests` |
| a name, bare or dotted | every key whose qualified name is it or ends in `.<name>`; `callers` and `tests` refuse two or more, listing them |

### The lines

```
show       <key> · <kind> · <path>:<line>-<end_line> · hash <first 8 hex of the hash>
callers    calls — <src key> · <src path>:<line>
           mentions — <src path>:<line> · <name>
tests      tests — <test path>:<line> · <src key>
where      <path> · <n>
floor      degraded — <degraded> · gov code where <name>
           not extracted for <ext> · gov code where <name>
empty      none — <target>
map        - code.<kit> — <files> files · <definitions> definitions · gov map code.<kit>
map <kit>  - <key> · <calls> calls, <tests> tests
```

### Inventory

Minted: `tools/playbook/gov_code.py` with `resolve_target`, `derive_callers`, `derive_callees`,
`derive_tests`, `render_code_map` and the verbs `show`, `callers`, `tests`, `where`, `map`;
`tools/lib/scan_words.py`, its function `scan_words`, the block `scan_words_py` and its `PARITY_ROWS`
row; five `[[usage]]` rows; `help/code.md`. A helper the build adds is asked of
`python tools/lexicon/lexicon.py --suggest` under `--as py.function` at the pass.

### Migration

None. The reader is new, and drift's signal keeps its output.

### Rollout

Live at landing wherever the `code` record derives. Where `derive_code_record` refuses, every verb but
`where` exits 2 naming the refusal.

### Files touched (estimate)

- `tools/playbook/gov_code.py` (new)
- `tools/lib/scan_words.py` (new)
- `tools/lib/resolve-python.test.sh`: the `scan_words_py` row
- `tools/drift-audit/drift_report.py`: the inline copy and the call
- `tools/govkit/usage.toml`: the five `[[usage]]` verb rows
- `tools/playbook/README.md`: the paragraph
- `help/code.md` (new)
- `help/README.md`

### Alternatives rejected

- **A SQL reader of the index in `gov_code.py`.** A second reader of TOOL-dTotalRecall-8's tables
  beside `derive_code_record` is the copy the charter's `[reuse]` rule refuses.
- **`where` over `grep -r` or Python's own walk.** `git grep` reads only tracked files, honours the
  index, and is the engine the clause names.
- **`gov map code` rendered only by `gov_map.py`.** TOOL-dTotalRecall-17's verdict is `lose` and
  TOOL-dTotalRecall-14 is DEFERRED on it, so no `gov_map.py` exists and the level-1 view would not
  exist either (section 8 F1).
- **The memory-tree home under its `requires_if` row for `playbook-render`.** It reads the record
  against the edge direction `tools/playbook/kit.toml` declares, its `requires` naming memory-tree
  (section 8 F3).

## 5. Production-readiness checklist

- security — read-only: the verbs read the record and run `git grep` with fixed flags, the words on
  stdin and the pathspecs after `--`, so no target reaches git as an option.
- perf / scale — one record read per verb from the cache; `where` is one `git grep`, 97 to 113 ms per
  query on gov's tree, PINNED 2026-10-18 at
  `memory/builds/dClosedLoop/build/2026-10-18-build-PLAY-dClosedLoop-1-research-code-orientation.md@5edb57a1c008:63`.
- error / empty / loading states — `none — <target>` on an empty answer, a refusal naming the
  record's refusal or the ambiguous candidates, and the floor when the record cannot answer.
- observability — the floor names why it fired; `where` prints counts per file.
- risks — a bare name shared by many definitions makes `callers` refuse; the refusal lists the keys
  to pass instead.
- testing — the plants of S9 and the parity row.
- migration — none.
- user docs — `help/code.md` and the kit README paragraph, S10.

## 6. Acceptance criteria

- **AC1** — When `python gov_code.py --fixture --plant show`, run in the playbook-render kit's
  directory, runs `show a.py::Base.g`, `show g` and `show a.py`, the first two print the one line
  `a.py::Base.g · function · a.py:<line>-<end_line> · hash <8 hex>`, and the third prints `a.py::f`,
  `a.py::Base`, `a.py::Base.g` and `a.py::Base.h` in that order.
  Red when: a method is not found by its bare name, or a file target lists out of line order.
- **AC2** — When the plant `callers` runs `callers f`, it prints a `calls — b.py::main` line and a
  `calls — test_a.py::test_f` line, and `callers h` prints only a `mentions — b.py:<line> · h` line.
  Red when: the `obj.h()` mention is printed as a `calls —` line, or a resolved call is missing.
- **AC3** — When the plant `tests` runs `tests f`, `tests Base.g` and `show Base.g`, the first prints
  one `tests — test_a.py:<line> · test_a.py::test_f` line, the second prints `none — Base.g` and exits
  1, and the third prints `a.py::Base.g`'s line.
  Red when: a definition no test calls is reported tested, or a dotted name resolves to no key.
- **AC4** — When the plant `where` runs `where f`, it prints `a.py`, `b.py` and `test_a.py` each with
  its count; and when `python tools/drift-audit/drift_report.py --json` runs at the pass tip and at
  the pass base, the `open_asks_cited_by_product_source` signal's `value`, `of` and `detail` are
  equal in the two.
  Red when: a non-word match is counted, a git failure reads as no match, or drift's signal moves.
- **AC5** — When the plant `floor` runs `show x.go::Run`, it prints `not extracted for go · gov code
  where Run` and `x.go · 1`; and its `callers f` at a `ceiling` of zero over an uncached scratch
  repository prints `degraded — time ceiling · gov code where f` and `where`'s lines.
  Red when: an unextracted file or a degraded record answers `none` without running `where`.
  fixture: the `none:go` entry is TOOL-dLinkedLibrary-21 S5's, absent from the record until that
  unit lands.
- **AC6** — When the plant `map` runs `gov_code.py map` and `gov_code.py map kx`, the first prints one
  `- code.<kit> —` line per kit, `- code.kx —` and `- code.- —` among them, each with its file and
  definition counts, and the second prints one line per definition of `kx`; the definition count on
  `kx`'s line equals the number of lines the second prints.
  Red when: a kit's count differs from its own listing, a definition is listed under a kit that does
  not hold its file, or the files under no kit are on no line.
- **AC7** — When the `scan_words_py` block, from its opening marker line to its closing one, is cut
  from the canonical `scan_words.py`, from `gov_code.py` and from
  `tools/drift-audit/drift_report.py`, and the three cuts are compared with `cmp`, they are
  byte-identical; and `grep -n "^scan_words_py|" tools/lib/resolve-python.test.sh` finds the
  block's row in its `PARITY_ROWS` table.
  Red when: a copy differs from the canonical, or no parity row holds the block.
- **AC8** — When `grep -n "gov code where" code.md` runs in the help directory, it finds the floor's
  section beside the five verbs; `grep -n "code.md" help/README.md tools/playbook/README.md` finds the
  link in both; and `py -3.15 tools/govkit/docs_leg.py --fingerprints` prints each of the five
  `gov_code.py` verb rows of S10 with the help page `code.md` as its one page.
  Red when: the page omits a verb or the floor, a link is absent, or a verb's row is anchored on no
  page or on two.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `kit epoch (shipped bytes move, the version moves)` · `code record` · `playbook render selftest` · `python resolver (behaviour + inline parity + idiom ban)` · `drift-audit selftest` · `drift-audit records` · `docs` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `recall floor arms`

New arm: tools/playbook/gov_code.py · covers AC1 AC2 AC3 AC4 AC5 AC6 · `gov_code.py --selftest`, run by TOOL-dLinkedLibrary-46's aggregate `code_record.py --selftest` under the landed `playbook render selftest` leg, its failing case staged by a `callers` that reads `mention` edges as `calls` · none
New arm: tools/lib/resolve-python.test.sh · covers AC7 · the `scan_words_py` `PARITY_ROWS` row, staged by one byte changed in drift's copy · none

## 8. Open questions

- **F1 — Where does `gov map code`'s render live, when `gov_map.py` is built only on a won replay?**
  TOOL-dTotalRecall-14 S1 holds the map renderer unbuilt on TOOL-dTotalRecall-17's `lose`. Options:
  (a) the level-1 code render in `gov_map.py`, absent on a loss; (b) the render in `gov_code.py` as
  `render_code_map`, printed by `gov_code.py map`, with `gov_map.py code` calling it through the
  namespace row's declared `render` when the map is built; (c) a second renderer in each file. (c)
  is two renders of one view. RESOLVED (agent, 2026-10-26, delegated): (b), rung 3, the most
  feature-rich survivor: the clause's level-1 view exists under either verdict, and `gov map code`
  prints it wherever `gov map` exists; I17 is refined to name `gov_code.py map` as the render and
  `gov_map.py code` as its map-side form. On a `lose`, the pass records the `gov map code` spelling
  carried by `gov_code.py map` alone as a deviation from cl-dClosedLoop-0251. widens: none · relaxes: none
- **F2 — The `git grep` primitive: extract it, or call `git grep` inline again?** Options: (a) inline
  in `gov_code.py`, a second copy of drift's batched call; (b) extract the canonical block at this,
  its second instance, carried inline by both kits under a parity row; (c) import drift's function
  across kits. (a) is the copy the charter's `[reuse]` rule refuses at a second instance; (c) crosses
  a kit boundary a copy-installed adopter cannot follow. RESOLVED (agent, 2026-10-26, delegated): (b),
  rung 3, the `PARITY_ROWS` pattern of TOOL-dTotalRecall-8 S5; the primitive is `scan_words` from
  rev-5. widens: none · relaxes: none
- **F3 — Which kit homes `gov_code.py`, now that the record landed in the playbook kit?** S1 wrote
  the reader into the memory-tree kit beside a memory-tree `code_record.py`. The record's module is
  `tools/playbook/code_record.py`, and `tools/memory-tree/kit.toml` declares `requires = []`, so a
  memory-tree module imports `derive_code_record` only under that descriptor's `requires_if` row for
  `playbook-render` (record `2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck`, row 18).
  Options: (a) `tools/playbook/gov_code.py`, importing `code_record` in process, with Files touched,
  the kit version line and the arm's suite re-pointed at the playbook kit; (b) the memory-tree path
  kept, reading `code_record.py --dump` as a process, which carries no call line and so needs a
  second resolver of `code_edge` or a new dump form on the parent; (c) no separate reader, the landed
  `neighbourhood` verb widened to take a definition seed; (d) the memory-tree path kept, importing
  `code_record` in process under the existing `requires_if` row, its `why` widened, as
  `tools/memory-tree/record_find.py#load_tag_index` imports `tag_index`. Recommendation: (a): one
  reader of the record text, the edge direction `tools/playbook/kit.toml` already declares (its
  `requires` names memory-tree), and S3's `mentions —` lines, which `neighbourhood` does not print,
  stay in reach; (d) is the runner-up, one reader too, at the cost of a second in-process read
  against that direction.
  TOOL-dLinkedLibrary-15, TOOL-dLinkedLibrary-16, TOOL-dLinkedLibrary-17 and TOOL-dLinkedLibrary-46
  read the record through the home this fork picks. RESOLVED (agent, 2026-12-04, delegated): (a),
  folded into sections 2 to 7 at rev-5.
  options: (a) > (d) > (b) > (c) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F4 — Where do the code files under no kit go on the level-1 map?** `code_file`'s `kit` cell is ""
  for a path with no `kit.toml` in a directory above it (`tools/playbook/code_record.py#derive_kit`),
  and an adopter with no kit directory has every file there. Options: (a) one more line, the kit
  spelled `-`, so `gov_code.py map -` lists those definitions; (b) those files left off the map. (b)
  leaves such an adopter an empty level-1 view while `show` answers for the same files.
  RESOLVED (agent, 2026-12-07, delegated): (a), rung 3, the most feature-rich: every code file
  sits on one line, and `-` is no directory name a `kit.toml` path yields.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, from the packet's Items 14, night pass point 3 items 4 and 6,
  the research record's section 4, Candidates, and section 5, Core and optional, TOOL-dTotalRecall-8
  and TOOL-dTotalRecall-14, and scout C's row for cl-0251.
- rev-2 · 2026-10-26 · section 3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-46, TOOL-dLinkedLibrary-52, promoted from the round-1 spec audit of the 25 unit specs; nothing else moved.
- rev-3 · 2026-10-28 · section 7 arm line · re-grounded by the cross-check record
  `2026-10-28-build-TOOL-dLinkedLibrary-1-parents-crosscheck`, row 43: the arm names
  TOOL-dLinkedLibrary-46's `code record selftest` leg, since TOOL-dTotalRecall-8 S13's `code record` leg
  runs `code_record.py --check` and no selftest.
- rev-4 · 2026-12-03 · section 1 · section 2 preamble, S1, S6, S8, S10 · section 3 Edges · section 4 Inventory, Files touched, Alternatives rejected · section 6 AC6 · section 7 · section 8 F3 added, open · section 10 · the leg line gains `branch-guard self-test`, whose guard `tools/memory-tree/check-memory-hygiene.sh` trips; the record is restated as built, `tools/playbook/code_record.py#derive_code_record` returning a `CodeRecord` with its row shapes, and the reader's kit is the open fork F3, its option (d) the in-process read under memory-tree's existing `requires_if` row for `playbook-render`; S8 and AC6 take F1's `lose` route, `gov_code.py map` alone, with `gov_map.py`, the `render` field and the `code` namespace row out of Files touched, by the brief 2026-12-03-prompt-TOOL-dLinkedLibrary-14-reground-brief and the record 2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck, rows 18 and 19.
- rev-5 · 2026-12-07 · section 1 · section 2 preamble, S1 to S10 · section 3, Edges · section 4 Evidence, Targets, The lines, Inventory, Rollout, Files touched, Alternatives rejected · section 5 · section 6 AC1 to AC8 · section 7 · section 8 F2, F3, F4 added · section 9 · section 10 · by the brief 2026-12-07-prompt-TOOL-dLinkedLibrary-14-alignment-brief, items R1 to R7 and its re-verification, against the run branch's head: R1, S6, the Edges bullet and AC5 read TOOL-dLinkedLibrary-21 S5's `none:<ext>` entry in `code_meta`'s `languages`, cited and not restated; R2, the preamble restates `code_row`, `code_file`, `code_edge` and `code_meta` by `tools/playbook/code_record.py#parse_code_record`, `tools/playbook/code_record.py#CodeRecord` and `tools/playbook/code_record.py#derive_code_record`, and the degraded path, an empty text read only after `code_meta`'s `degraded`; R3, every bare line cite is a symbol or a pin of the research record at blob `5edb57a1c008`, the lines fence spells placeholders, and every section sign before a digit is spelled by name; R4, the Files touched notes moving `KIT_DRIFT_AUDIT_VERSION` and `KIT_MEMORY_TREE_VERSION` are dropped, and `tools/memory-tree/check-memory-hygiene.sh` with them, the lander minting every version; R5, S10's page gets one `[[usage]]` row per verb in `tools/govkit/usage.toml`, each anchored once with its `--fingerprints` value, no `policy:` anchor, and it links `code-languages.md` rather than that page linking it; R6, the parity suite's `PARITY_ROWS` is a static table, so its row is an edit while its marker scan finds both copies, and no Files touched path is on the `watch:` list of `memory/guides/SESSION-KICKOFF.md`; R7, the symbol index stays out of Files touched, run by its generator at the pass, in section 3; R8, F3's (a) is folded: the reader is `tools/playbook/gov_code.py`, the README paragraph `tools/playbook/README.md`'s; R9, the drift donor is `tools/drift-audit/drift_report.py#build_open_asks_cited_by_source`, not `build_open_asks_cited_by_product_source`; R10, the lexicon refuses the verb `grep`, so the primitive is `scan_words` in `tools/lib/scan_words.py` under the row `scan_words_py`; R11, a record's `kind` is `function` or `class`, never `method`, a mention's `dst` is the last name segment, and the record never sees an `eval` body, so S2, S3, S9, AC1 and AC2 are restated with an `obj.h()` mention; R12, AC3's `Base.g` named no key under the last-segment rule, so a name now matches a qualified name that is it or ends in it; R13, a cached text ignores the `ceiling`, so AC5's degraded case derives at a `ceiling` of zero over an uncached scratch repository in process, not by `code_record.py --ceiling`; R14, a kit is `code_file`'s `kit` cell, a directory below the root, so the fixture's kit is `kx/` and F4 settles the files under no kit; R15, the leg line, re-derived by `check-spec-tokens.py --legs-for` over the paths left, drops `branch-guard self-test` and `policy fixtures` and gains `code record`, `drift-audit records`, `docs`, `govkit selftest`, `govkit refusal join` and `recall floor arms`. Hand-offs: TOOL-dLinkedLibrary-15 and TOOL-dLinkedLibrary-46 read `tools/playbook/gov_code.py`, not a memory-tree path; TOOL-dLinkedLibrary-16 reads `derive_callers`, `derive_callees` and `derive_tests` in process from the playbook-render kit; TOOL-dLinkedLibrary-52's `grep_words` is `scan_words`; TOOL-dLinkedLibrary-2's `callers` verb is unchanged; TOOL-dLinkedLibrary-21's entry is read as `none:<ext>`.
- rev-6 · 2026-12-07 · section 3, Edges · section 7 · by the brief 2026-12-07-prompt-TOOL-dLinkedLibrary-14-handoff-brief, items R1 and R2, against TOOL-dLinkedLibrary-46 rev-5 and TOOL-dLinkedLibrary-16 rev-7: R1, unit 46 builds no `code record selftest` leg, its aggregate `tools/playbook/code_record.py --selftest` running under the landed `playbook render selftest` leg, so the hands-off to unit 46 and the `tools/playbook/gov_code.py` arm line name that leg; the rev-3 line keeps the name as its own history; R2, unit 16's S3 renders its slot from `tools/playbook/code_record.py#print_neighbourhood` and calls none of `derive_callers`, `derive_callees` and `derive_tests`, so the hands-off to unit 16 is restated to that read and kept as the pair of the consumes-from bullet unit 16 keeps for the edge. Nothing else re-derived.

## 10. Reuse audit

The seams extended: TOOL-dTotalRecall-8's `tools/playbook/code_record.py#derive_code_record` and the
`tools/playbook/code_record.py#CodeRecord` it returns, the one record this reader reads, imported in
process from the reader's own kit; drift-audit's batched `git grep` in
`tools/drift-audit/drift_report.py#build_open_asks_cited_by_source`, extracted as `scan_words` at its
second instance; and the scratch repository of `tools/playbook/gov_tag.py#build_scratch_dir` and
`tools/playbook/gov_tag.py#write_commit`, which `tools/playbook/code_record.py#run_selftest` already
builds its plants with. `python tools/codebase-map/reuse_lookup.py "find callers tests and definition
of a symbol with git grep word search fallback"` ranked name stems (`git`, `search`, `run_git`,
`read_git_output`, `python_symbols`, `render_symbols_json`); none reads callers or tests, so no
existing seam fits the verbs themselves. `tools/codebase-map/map_lib.py#python_symbols` reads public
module-level names only, `tools/playbook/code_record.py#print_neighbourhood` is seeded by a path and
prints no mention, and `tools/memory-tree/annotations.py#read_code_rows` reads `code_row` alone, for
a note's span. Scout C's lines agreed with source at the run branch's head, cited by symbol in
section 4 Evidence; its "`gov map code` is `gov_map.py code`, not a new script" is refined by section
8 F1, since `gov_map.py` is unbuilt on the `lose` verdict. The recall query returned scout C's rows
and the walk record, nothing that reads the record's edges.

Recall terms used: `python tools/memory-recall/query.py "how does an agent find the callers tests and definition of a code symbol" --terms "gov code show callers tests where git grep floor code record definition key degraded night pass"`
