# TOOL-dLinkedLibrary-12 — the `marker` namespace's members, one per existing `gov:` word, and the check that refuses an unregistered one

**Status:** CLOSED · rev-8 · 2026-12-05 · node d · Tier-2 · base 5fede642 · streams tooling · order 3 · advances TOOL-dLinkedLibrary-26

**Carries:** cl-dClosedLoop-0249@49ce83a8 whole

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-fix-return.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-fix-return.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-23 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-b.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-b.md) | research | TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-1 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-27-build-TOOL-dLinkedLibrary-12-deviation-121.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-12-deviation-121.md) | deviation | — |
| [2026-10-28-build-TOOL-dLinkedLibrary-12-deviation-122.md](../build/2026-10-28-build-TOOL-dLinkedLibrary-12-deviation-122.md) | deviation | — |
| [2026-12-05-build-TOOL-dLinkedLibrary-12-acceptance-ledger.md](../build/2026-12-05-build-TOOL-dLinkedLibrary-12-acceptance-ledger.md) | journal | — |
| [2026-12-05-build-TOOL-dLinkedLibrary-12-red-fix-4.md](../build/2026-12-05-build-TOOL-dLinkedLibrary-12-red-fix-4.md) | red-fix | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-112 TOOL-dLinkedLibrary-113 TOOL-dLinkedLibrary-114 TOOL-dLinkedLibrary-115 TOOL-dLinkedLibrary-116 TOOL-dLinkedLibrary-117 |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-74 |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-12-1-prompt-writer.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-12-1-prompt-writer.md) | log | — |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-12-2-spec-writer.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-12-2-spec-writer.md) | log | — |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-12-3-prompt-writer.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-12-3-prompt-writer.md) | log | — |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-12-4-spec-writer.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-12-4-spec-writer.md) | log | — |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-12-build-brief.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-12-build-brief.md) | journal | — |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-12-divergence-brief.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-12-divergence-brief.md) | journal | — |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-12-revision-brief.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-12-revision-brief.md) | journal | — |
| [2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md](../reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |

<!-- /gen:spec-records -->

## 1. Goal

The `gov:` prefix marks a line for a machine: a version marker, a fan-out claim, a region pair, an
idiom-ban waiver, a rendered page's head line. At HEAD `1bdcd8f33` it is spelled 36 ways outside the
memory tree (DERIVED by §4's census command): one in a comment that claims a marker no file carries,
one read by nothing since the check that read it retired, two written as stems, and five composed as
origin labels. Nothing says which words exist or which check reads each (the systems round's M33,
`memory/builds/dClosedLoop/build/2026-10-16-build-PLAY-dClosedLoop-1-systems.md@687597bb5880:324`).
TOOL-dTotalRecall-9 S1 registers the `marker` namespace and its extractor `extract_marker`, tag
`marker.<word>`; this unit gives the namespace its members, one per existing word with the check that
reads it, and refuses a `gov:` word no member declares.

## 2. Scope (IN)

Precondition, landed: TOOL-dTotalRecall-9 S1's extractor and its `marker` row in
`tools/playbook/namespaces.toml`, which names it as `record_extract:extract_marker`. The extractor is
the playbook kit's `tools/playbook/record_extract.py#extract_marker`, called as
`extract_marker(_ctx, _path, text)`, in a module that imports `tag_index` at load. It returns
`(tag, kind, line, end_line, text)` rows, one per word per file at the word's first line, matched by
`tools/playbook/record_extract.py#MARKER_RE` and kept where `tools/playbook/tag_index.py#parse_tag`
accepts the tag. A kit imports no sibling kit at import time (TOOL-dGroundRules-1 §4), and
PLAY-dOrderedCharter-19 S2's `read_namespaces` is the playbook kit's, so this unit reads no namespace
row and adds no second extractor. It reaches the playbook kit's one at call time through
`tools/memory-tree/record_find.py#load_tag_index`, which returns `(tag_index, record_extract)` and
raises `FindError` naming the kit where it does not resolve (§8 F4).

- **S1** — The member registry, `tools/memory-tree/marker-words.toml`: one `[[marker]]` row per word,
  with `word`, `reader` (`none`, or the tracked path that reads it), `reads` (one line: what the reader
  does with it), `kind` (`marker`, `pair`, `waiver`, `fixture` or `label`) and `owner` (the unit that
  registered it). A `label` row's `reader` is the path that composes or asserts the label (§8 F6).
  A reader under the tool root is spelled `{prefix}/<path under the tool root>`, the render token the
  install-prefix ban drains, and a reader outside it as its repository path (§8 F7).
  `read_marker_words(root)` in `tools/memory-tree/annotations.py` reads it, resolving `{prefix}/`
  against this kit's own tool root, the parent directory of `tools/memory-tree/tree_lib.py#kit_rel`,
  and refuses a row missing a field, a duplicate `word`, a `word` outside the namespace grammar's `seg`,
  a `kind` outside the five, or a `reader` that is neither `none` nor, once resolved, a tracked path; a
  refusal names the row and its `reader` as written. The tracked paths are read once, by
  `read_tracked_paths(root)`, a `git ls-files -z` through `tools/memory-tree/tree_lib.py#read_git_output`.
  A bare reader under the tool root resolves and is read as valid here: the install-prefix ban, not
  this check, refuses its spelling in the shipped registry. Observed by AC1 and AC4.
- **S2** — The members, one row per word of §4's census, re-counted at the pass by S3's own population:
  33 whole words and two stems, `argv` and `conf-allow`, which name a begin and end pair (DERIVED at
  HEAD `1bdcd8f33`). The `note` and `feature` rows are this unit's, at the readers HEAD holds (§8 F5).
  Observed by AC1.
- **S3** — The check, `check_marker_words(root, conf)` in `tools/memory-tree/annotations.py`, the first
  arm of the module's CLI `python tools/memory-tree/annotations.py check [--only markers]`. It calls
  the playbook kit's `extract_marker` over the text of every tracked file outside `MEMORY_ROOT`, each
  word's site the line of its first row in that file. It strips one trailing hyphen from a word, since
  a stem written as a prefix (`gov:conf-allow-`) passes `parse_tag` with the hyphen kept. It refuses
  both ways: a word no row declares, printed
  `annotations: markers: unregistered gov: word <word> at <path>:<line>`; a row whose word no file
  carries, printed `annotations: markers: <word> is registered and appears nowhere`. A row whose
  `reader` is `none` prints `annotations: markers: unread — <word>: <reads>` and does not red. A
  playbook kit that does not resolve prints one `annotations: markers: refused — <FindError text>` line
  and exits 2. An empty population, no word found or no row read, prints one
  `annotations: markers: unarmed — <why>` line and exits 1. Exit 1 on any refusal. Observed by AC2,
  AC3 and AC5.
- **S4** — The stale claim at its source. `.githooks/pre-commit@2f5585c78fd8:131` says the `gate_at`
  probe "carries an in-line `gov:root-fixture` marker"; TOOL-aRepatriatedFork-30 made the
  install-prefix gate a pure ban, and no line carries the marker. The comment is rewritten to name no
  marker, so the word leaves the census rather than being registered. Observed by AC6.
- **S5** — The module, `tools/memory-tree/annotations.py`, created here with `main(argv)`, the CLI's
  `check` verb, its `--only <arm>` filter, an `ARMS` table holding `markers` alone, and its
  `--selftest`, run by `run_selftest()`, which composes each scratch repository with
  `build_scratch_tree(base, name, files)` inside the base the kit's
  `tools/memory-tree/history_store.py#build_scratch_dir` yields and clears, never a swallowed `rmtree`. Shared interface
  I10's other arms are TOOL-dLinkedLibrary-4's and TOOL-dLinkedLibrary-17's, each one more `ARMS`
  entry. Observed by AC2 and AC7.
- **S6** — The declarations of the reach and the CLI. The `playbook-render` row of
  `tools/memory-tree/kit.toml`'s `requires_if` gains this reader in its `why`, as F4 (a) states; the
  `marker` row of `help/tags.md`'s namespace table names the registry and the CLI; and
  `tools/memory-tree/README.md` gains one paragraph on both. Observed by AC9.

## 3. Non-goals (OUT)

- The extractor, the namespace row and the index rows: TOOL-dTotalRecall-9 S1's, called here.
- The `gov:end` and `gov:legacy` words, which no tracked file outside the memory tree carries at HEAD
  `1bdcd8f33`: TOOL-dLinkedLibrary-4 and TOOL-dLinkedLibrary-23 each add their row with the first line
  that writes the word.
- Retiring `gov:bounded-fanout`, which nothing reads since TOOL-dGroundRules-10 (`2ebafd441`): the
  clause registers the existing words; S3 prints it `unread` on every run, and its sites are the
  owner's to keep or clear.
- The waiver words as ledger populations: no clause of this build registers them; TOOL-dWitnessedBar-13
  owns the factory that would.
- The `annotations` leg: TOOL-dLinkedLibrary-7 adds the row that runs `annotations.py check`.
- `gov:` words inside `memory/`: records quote markers as evidence, and a quoted word marks nothing.
- The kit version bump. `tools/push-main.sh`'s head comment (TOOL-aMendedFleet-65) says kit versions
  are minted at landing and a branch owes no bump; `tools/govkit/govkit.py#cmd_mint` writes them into
  the prepared merge. This unit touches no `KIT_*_VERSION` constant and no `gov:kit` marker, so
  `tools/memory-tree/check-memory-hygiene.sh` is not in Files touched.
- The region census's sites outside this unit: `python tools/lib/region.py --census` lists them, and
  TOOL-dLinkedLibrary-43 re-points the parsers among them. This unit adds no site (AC8).

### Edges

- **hands-off** `TOOL-dLinkedLibrary-4` — `marker`, the namespace's member registry: the `note` and `feature` rows this unit registers at their HEAD readers, which unit 4 re-points to its parser, the `end` row it adds, and `annotations.py`'s `ARMS` table its arms join
- **hands-off** `TOOL-dLinkedLibrary-7` — `marker`, the members whose rows the lookup's query arm reads, and `annotations.py --selftest` the `annotations selftest` leg runs
- **hands-off** `TOOL-dLinkedLibrary-23` — `marker`, the member registry its `legacy` row joins
- **consumes-from** external — dTotalRecall's `extract_marker` and the `marker` namespace row (TOOL-dTotalRecall-9 S1), reached through `record_find.py`'s `load_tag_index` (TOOL-dTotalRecall-43 S10); dOrderedCharter's namespace registry (PLAY-dOrderedCharter-19 S2), whose `marker` row names the playbook kit's extractor
- **hands-off** `TOOL-dLinkedLibrary-40` — `marker-words.toml`, the registry the `legacy` row joins (id 3)
- **hands-off** `TOOL-dLinkedLibrary-48` — `read_marker_words` and `check_marker_words`, whose reader resolution and owned-row rule unit 48 states for an adopter: a `{prefix}/<path>` reader, which this unit resolves against its own tool root, unit 48 resolves through the install (id 59)
- **hands-off** `TOOL-dLinkedLibrary-52` — `annotations.py`'s selftest plants, which unit 52 composes at run time (id 14)
- **hands-off** `TOOL-dLinkedLibrary-62` — S1's refusal of an untracked `reader` and AC4, which unit 62 keeps live for rows this repository's builds own (id 26 of the spec audit of units 37 to 53)

## 4. Design

### The census

Read at HEAD `1bdcd8f33` with `git grep -ohE "gov:[a-z0-9][a-z0-9-]*" -- . ':!memory' | sort | uniq -c`,
each reader read at the symbol or blob-pinned line cited. Every count is DERIVED by that command, and
S3 re-derives the words at the pass.

| word | sites | kind | reader | what it reads |
|---|---|---|---|---|
| `kit` | 212 | marker | `tools/check-kit-versions.sh@81032ebf80ef:313` | each kit's version marker against its constant |
| `handoff` | 82 | marker | `tools/roles/spawn-guard.js#HANDOFF_MARK` | a rendered handoff's head line; `tools/roles/handoff.py#render_handoff` writes it |
| `fixed-verifiers` | 57 | marker | `tools/workflows/check-verifier-fanout.js#FIXED_MARK` | a fan-out split claim |
| `sequential-agents` | 46 | marker | `tools/workflows/check-verifier-fanout.js#SEQ_MARK` | a sequential loop's bound |
| `fact` | 36 | marker | `tools/roles/roles_lib.py#FACT_RE` | a handed fact's line; `tools/roles/spawn-guard.js#FACT_RE` spells it again |
| `lens-slots` | 34 | marker | `tools/workflows/render_lenses.py#MARKER` | a lens-slot literal's line |
| `playbook` | 33 | pair | `tools/playbook/render_playbook.py#REGION_OPEN` | the charter's rendered region, with `REGION_CLOSE` |
| `repo` | 21 | pair | `tools/playbook/render_playbook.py#REPO_OPEN` | the repository units' slot, with `REPO_CLOSE` |
| `literal-python` | 21 | waiver | `tools/lib/resolve-python.test.sh@0b216a756219:2438` | the idiom ban's skip |
| `fixed-writers` | 19 | marker | `tools/workflows/check-verifier-fanout.js#WRITER_MARK` | a writer split's claim |
| `practices` | 17 | pair | `tools/roles/roles_lib.py@fbd3b68a6241:90` | the charter's practices region, `PRACTICES_OPEN` and `PRACTICES_CLOSE` |
| `lens-optins` | 14 | marker | `tools/workflows/render_lenses.py#OPTIN_MARKER` | a lens opt-in literal's line |
| `bounded-fanout` | 13 | marker | `none` | unread since TOOL-dGroundRules-10; `tools/workflows/REVIEW-PROTOCOL.template.md@81238a960b4c:130` documents it |
| `conf-allow-begin`, `conf-allow-end` | 8, 10 | pair | `tools/unattended/check-unattended.sh@b27a85448363:3814` | check 22's allow-list region |
| `shim` | 7 | pair | `tools/govkit/shims.py#MARKER` | a shim's `>>>` and `<<<` lines |
| `note` | 6 | marker | `tools/playbook/edge_grammar.py#NOTE_RE` | a note's `refs=` segment |
| `argv-begin`, `argv-end` | 6, 5 | pair | `tools/unattended/check-unattended.sh#read_argv_flags` | the driver's top-level flags, check 26 |
| `rendered` | 5 | marker | `tools/playbook/render_playbook.py#render_reference_pages` | a reference page's head line, compared under `--check`; `render_reference_page` writes it |
| `item` | 5 | label | `tools/loop/loop_items.py#RENDER_PROBE` | the delta report's `[gov:item ` lines |
| `alpha` | 4 | label | `tools/playbook/fixtures/composition.py#arm_over_budget` | a fixture origin's label in the budget line |
| `resume-schedule-set`, `resume-schedule-default` | 3, 2 | marker | `tools/unattended/check-unattended.sh@b27a85448363:3867` | check 46's closed set and default |
| `one-extractor` | 3 | waiver | `tools/memory-tree/check-memory-hygiene.test.sh@caa7a9376368:2117` | the suite's one admitted extractor |
| `literal-resolve` | 3 | waiver | `tools/codebase-map/selftest.py#test_kit_commits_to_abspath` | the `resolve()` ban's skip |
| `lander-mode-set`, `lander-mode-default` | 3, 2 | marker | `tools/unattended/check-unattended.sh@b27a85448363:3841` | check 45's closed set and default |
| `feature` | 2 | marker | `tools/playbook/record_extract.py#FEATURE_RE` | a feature-tag anchor |
| `unit` | 1 | label | `tools/playbook/render_playbook.py#render_delta_report` | the origin label of a unit no origin claims |
| `roles` | 1 | label | `tools/playbook/render_playbook.py#render_delta_report` | the roles origin's label, quoted in `help/composition.md` |
| `fixture-mark` | 1 | fixture | `tools/playbook/gov_tag.py#MEMORY_FILES` | a planted marker its scratch tree's extractor reads |
| `demo` | 1 | label | `tools/govkit/selftest.py#check_update_safety` | a fixture origin's label in a delta line |
| `conf-allow` | 1 | pair | `tools/unattended/check-unattended.test.sh@3c2363c8abe4:7019` | the stem a sed address names both by |
| `argv` | 1 | pair | `tools/unattended/check-unattended.sh@b27a85448363:5157` | the stem its comment names the pair by |
| `root-fixture` | 1 | — | none | a claim in a comment; S4 corrects it |

Thirty-three whole words, two stems and one stale claim: 35 members (DERIVED at HEAD `1bdcd8f33`).
Rev-6 counted 21 members at base `5fede642` (PINNED); since then `an-older-writer-mark` left the tree,
fifteen words arrived, and the fan-out readers moved from `tools/hooks/agent-cap.js`, which HEAD no
longer tracks, to `tools/workflows/check-verifier-fanout.js`. The five `label` words are origin labels
`tools/playbook/render_playbook.py#render_delta_report` composes as `gov:<origin>` and `gov:<kind>`,
written into fixtures and help pages that quote its output (§8 F6).

The census cites each reader by its repository path and symbol, which is evidence in a record. Every
reader HEAD names sits under the tool root, so each row spells its reader `{prefix}/<path>`: the
census path, its symbol or blob pin dropped and its leading `tools/` written `{prefix}/` (§8 F7).

### The registry row

```toml
[[marker]]
word = "argv-begin"
reader = "{prefix}/unattended/check-unattended.sh"
reads = "read_argv_flags: the driver's top-level flags between the argv pair, check 26"
kind = "pair"
owner = "TOOL-dLinkedLibrary-12"
```

### The module's shape

```python
ARMS = {"markers": check_marker_words}        # TOOL-dLinkedLibrary-4 and -17 add theirs
def read_tracked_paths(root): ...              # git ls-files -z at root, read once per run
def build_scratch_tree(base, name, files): ... # one selftest scratch repository, every file added
def main(argv): ...                            # check [--only <arm>] · --selftest
def run_selftest(): ...                        # the arm of §7
```

Each finding line opens `annotations: <arm>: `, so the leg TOOL-dLinkedLibrary-7 adds reads one prefix.

`annotations.py` imports `record_find` as a module, never `from record_find import`, and
`check_marker_words` calls `record_find.load_tag_index()` inside its body, never at import, reading
the extractor from the `record_extract` it returns. That is the one reach AC7 greps for.

### The region factory

`annotations.py` reads no marker-delimited region: it finds a word anywhere on a line through the
playbook kit's `MARKER_RE`, and holds no module-level marker constant of its own. The census of
`tools/lib/region.py#scan_census` counts a constant whose name `tools/lib/region.py#CONSTANT_NAME_RE`
matches and whose value opens `<!--` or `#`, used by a string method or an equality test, so it counts
nothing in this module, and AC8 observes that. The factory's contract is a line equal to a marker and
a pair of such lines; a word inside a line is outside it. `.githooks/pre-commit` gains a comment and no
reader, and the toml, the README and the help page are data and prose.

### Inventory

| Minted | Kind | Lexicon cell, asked at HEAD `1bdcd8f33` |
|---|---|---|
| `tools/memory-tree/marker-words.toml` | registry | none: no `toml.file` cell is declared |
| `tools/memory-tree/annotations.py` | module, CLI verb `check` | none: no `py.file` cell is declared |
| `read_marker_words`, `check_marker_words`, `main`, `run_selftest` | Python functions | `py.function`: each answered OK |
| `read_tracked_paths`, `build_scratch_tree` | Python functions | `py.function`: each answered OK at HEAD `d7aa91cfa` |
| `check`, the CLI verb | asked as `py.function` | OK, `check` a declared verb |
| `ARMS` | Python constant | none: no `py.constant` cell is declared |
| the 35 `[[marker]]` rows | registry rows | none |

The lexicon refuses no minted name and reads none as unruled, so `.lexicon.conf`'s
`VERB_OFFENDER_PIN` does not move and `.lexicon.conf` is not in Files touched. No memory-tree helper
lists every tracked path (`tools/memory-tree/design_lib.py#read_tracked_builds` lists the builds folder
alone), so `read_tracked_paths` is minted; `build_scratch_tree` composes a repository inside the
directory `tools/memory-tree/history_store.py#build_scratch_dir` yields, imported from that module of
this kit. The build mints no name beyond this table: a helper it needs is a revision of this table,
asked first with `python tools/lexicon/lexicon.py --suggest <name> --as py.function`.

### Migration

None: the registry is new, and every word the tree carries at the pass is a row, so the first run is
green over it.

### Rollout

Live as a CLI at landing; the bar reads it once TOOL-dLinkedLibrary-7's leg lands in this build.

### Files touched (estimate)

- `tools/memory-tree/annotations.py`: S1, S3, S5
- `tools/memory-tree/marker-words.toml`: S2
- `.githooks/pre-commit`: S4's comment
- `tools/memory-tree/kit.toml`: S6, the `playbook-render` row's `why`
- `tools/memory-tree/README.md`: S6, one paragraph
- `help/tags.md`: S6, the `marker` row

### Alternatives rejected

- **A `members` column on the namespace row.** The row is PLAY-dOrderedCharter-19 S2's schema; a list
  there changes a parent's registry, and a word's reader and kind do not fit one cell.
- **Registering `root-fixture`.** A row would make a false comment true by declaration; S4 corrects the
  comment instead.

## 5. Production-readiness checklist

- security — read-only over tracked text; no write path.
- perf / scale — one extractor pass over the tracked files outside the memory tree, as the index build
  already makes; the playbook kit is loaded once per run.
- error / empty / loading states — an empty population prints `unarmed` and exits 1, never green over
  nothing; an unresolved playbook kit prints `refused` and exits 2; an unreadable registry is a named
  refusal.
- observability — every refusal names the word, the path and the line; unread words print every run.
- risks — a new `gov:` word in a tool, an origin label in a fixture included, now needs a registry row
  in the same commit; the refusal names it. The registry, the module and the README are tracked under
  the tool root, so `tools/check-install-prefix.sh` reds any kit path they spell bare, `<kit>/<file>`
  included: a row spells a reader there `{prefix}/<path>`, and the docstring and README paragraph spell
  a kit path only through a token its `DRAINED` pattern names, `<prefix>/` among them (§8 F7). A
  `{prefix}/` reader resolves against this checkout's tool root; in an adopter that resolution is
  TOOL-dLinkedLibrary-48's.
- testing — AC1 to AC9 by a pass; the arm of §7 at the close.
- migration — none.
- user docs — `help/tags.md`'s `marker` row names the registry and the CLI; the memory-tree README
  gains the paragraph.

## 6. Acceptance criteria

- **AC1** — When `python annotations.py check --only markers` runs from the memory-tree kit's
  directory at the pass tip, it exits 0 and prints `annotations: markers: unread — bounded-fanout`
  once, and every word the census command of §4 prints, one trailing hyphen stripped and
  `root-fixture` gone, has a row in `marker-words.toml`; and `git grep -h -E "^reader = " --
  tools/memory-tree/marker-words.toml | grep -v -E "^reader = \"(none|\{prefix\}/[^\"]+)\"$"` prints
  nothing.
  Red when: a word of the tree has no row, the unread word prints nothing, or a row spells its reader
  bare.
  figure: DERIVED at the pass; 35 members at HEAD `1bdcd8f33`.
- **AC2** — When a scratch tool file carrying `# gov:planted-word` is added to a scratch clone and
  `python annotations.py check --only markers` runs there, it exits 1 printing
  `unregistered gov: word planted-word` and the file's path and line.
  Red when: the planted word passes.
- **AC3** — When a row `word = "never-written"` is added to the registry in a scratch clone, the check
  exits 1 printing `never-written is registered and appears nowhere`.
  Red when: a registered word with no site passes.
- **AC4** — When the registry in a scratch clone holds a row whose `reader` names an untracked path,
  spelled bare or as `{prefix}/<path>`, a row whose `kind` is `other`, or a second row for `kit`,
  `python annotations.py check --only markers` exits 1 naming the row, and a `{prefix}/` row whose
  resolved path is tracked passes.
  Red when: a malformed registry is read as valid, or a `{prefix}/` reader is read unresolved.
- **AC5** — When the check runs over a scratch clone whose `memory/` carries a record quoting
  `gov:planted-word`, it exits 0.
  Red when: a word quoted in a record is refused.
- **AC6** — When `git grep -n "gov:root-fixture" -- . ':!memory'` runs at the pass tip, it prints
  nothing.
  Red when: the comment still claims the marker.
- **AC7** — When `git grep -n -E "read_namespaces|^ *(import|from) +(tag_index|record_extract)" --
  tools/memory-tree/annotations.py` runs at the pass tip, it prints nothing, and `git grep -n -E
  "load_tag_index|MARKER_RE" -- tools/memory-tree/annotations.py` prints the one call F4 (a) picks,
  indented inside a function body, and no second.
  Red when: the check imports the playbook kit at import time, reads the namespace registry, or holds a
  second reach beside the one F4 picks.
- **AC8** — When `python tools/lib/region.py --census | grep -F annotations.py` runs at the pass tip,
  it prints nothing.
  Red when: the module reads a marker region by a constant of its own outside the factory.
- **AC9** — When `git grep -n -F annotations.py -- tools/memory-tree/kit.toml help/tags.md
  tools/memory-tree/README.md` runs at the pass tip, each of the three files prints at least one line.
  Red when: the reach is undeclared, or the CLI is unnamed on the help page or in the README.

## 7. Gates

`memory hygiene` · `policy fixtures` · `kit version markers` · `lexicon naming predicates` · `spec tokens (a spec's own names resolve)` · `install-prefix (shipped surface)` · `cleanup posture (a tree removal that swallows its error)`

New arm: tools/memory-tree/annotations.py · covers AC2 AC3 AC4 AC5 · its selftest's scratch tree with a planted unregistered word, a registered word no file carries, a malformed row, an untracked reader in each spelling and a quoted word under the memory root, the failing case each passing the check · none

The arm runs under the `annotations` leg TOOL-dLinkedLibrary-7 lands, which runs this module's
`check` and `--selftest`; until it lands the main loop runs the arm at the close. `policy fixtures`
is the leg `tools/memory-tree/kit.toml` trips; `kit version markers`, `lexicon naming predicates`,
`install-prefix (shipped surface)` and `cleanup posture (a tree removal that swallows its error)`
carry no guard and run on every change. The last two are named because a bare reader under the tool
root reds the first (§8 F7) and a selftest teardown by `rmtree` with its errors swallowed reds the
second.

## 8. Open questions

- **F1 — Which text is the population: every tracked file, or every file outside the memory tree?**
  Options: (a) every tracked file, the extractor's own population; (b) outside `MEMORY_ROOT`. Records
  quote markers as evidence (this build's specs quote `gov:note` before TOOL-dLinkedLibrary-4 registers
  it), so (a) reds on a quotation that marks nothing and would make every record writer register words.
  Recommendation (b). Rung 3. RESOLVED (agent, 2026-10-26, delegated): (b). widens: none · relaxes: none
- **F2 — How are the two fragments registered?** `gov:conf-allow-` sits in a sed address
  (`tools/unattended/check-unattended.test.sh@3c2363c8abe4:7019`) and `gov:argv` in a comment naming
  the sentinel pair (`tools/unattended/check-unattended.sh@b27a85448363:5157`). Options: (a) rewrite
  both to whole words; (b) register each as a `pair` stem, the check stripping one trailing hyphen.
  (a) edits the unattended kit's own suite, whose run is waived for this landing (README rule 8), so
  its edit would land unobserved. (b) is true to what each site names, the pair by its stem.
  Recommendation (b). Rung 3. RESOLVED (agent, 2026-10-26, delegated): (b). widens: none · relaxes:
  none
- **F3 — Is a word nothing reads refused?** Options: (a) refused, `bounded-fanout` cleared from its
  sites in this unit; (b) registered with `reader = "none"` and printed `unread` on every run. The
  clause asks for members over the existing words, and (a) edits the workflow scripts and their
  templates for a marker the review protocol still documents
  (`tools/workflows/REVIEW-PROTOCOL.template.md@81238a960b4c:130`). Recommendation (b). Rung 3.
  RESOLVED (agent, 2026-10-26, delegated): (b). widens: none · relaxes: none
- **F4 — How does `annotations.py` reach the playbook kit's `extract_marker`?** The rev-4 precondition
  assumed a memory-tree `record_extract.py`; as built the extractor is
  `tools/playbook/record_extract.py#extract_marker`, which imports `tag_index`. Options: (a) at call
  time through `tools/memory-tree/record_find.py#load_tag_index`, which already reaches the playbook
  kit's `record_extract` and `tag_index` by the inline `resolve_kit_dir` block under the `playbook-render`
  `requires_if` row of `tools/memory-tree/kit.toml` (TOOL-dTotalRecall-43 S10), that row's `why` gaining
  this reader, and an unresolved kit printing one `refused` line, exit 2; (b) a subprocess verb, a
  `--print-markers` flag on the playbook kit's `record_extract.py` read as
  `tools/playbook/tag_index.py#read_roles_rows` reads the roles kit's `--print-rows`; (c) a parity copy
  of `MARKER_RE` in memory-tree under a parity row; (d) the check moved into the playbook kit, beside
  its extractor. Recommendation: (a), the seam memory-tree already holds for this exact reach, with no
  new verb, copy or module move. RESOLVED (agent, 2026-12-04, delegated): (a). options: (a) > (b) > (d) > (c) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F5 — Who registers `note` and `feature`, which HEAD now carries?** Rev-6 left both to
  TOOL-dLinkedLibrary-4, to add with the first line that writes each. At HEAD `1bdcd8f33`
  `tools/playbook/edge_grammar.py#NOTE_RE` reads `gov:note` and `tools/playbook/record_extract.py#FEATURE_RE`
  reads `gov:feature`, so S3's first run reds on both unless a row declares them. Options: (a) this
  unit registers both at their HEAD readers, and unit 4 re-points each row's `reader` when its parser
  lands; (b) the population drops both words until unit 4 lands; (c) both stay unregistered and the
  first run is red until unit 4 lands. (a) keeps the both-ways check whole and the Migration line true;
  (b) carves a word list into the check that unit 4 must remember to remove; (c) lands a red check.
  Recommendation (a). RESOLVED (agent, 2026-12-05, delegated): (a). options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F6 — How are origin labels registered?** `tools/playbook/render_playbook.py#render_delta_report`
  composes `gov:<origin>` and `gov:<kind>` labels, and fixtures and help pages quoting its output carry
  `alpha`, `demo`, `item`, `roles` and `unit`. None marks a line for a reader of markers. Options:
  (a) a fifth kind, `label`, each word a row whose `reader` is the path that composes or asserts it;
  (b) each word a `fixture` row; (c) the population drops `help/` and fixture text. (a) states what
  each word is and keeps every site in the check; (b) names `help/composition.md`'s labels fixtures,
  which they are not; (c) drops real markers with them, `gov:rendered` among them, and edits the
  parent's population. Recommendation (a). RESOLVED (agent, 2026-12-05, delegated): (a). options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F7 — How is a `reader` under the tool root spelled?** The registry is tracked under the tool root,
  and `tools/check-install-prefix.sh` is a pure ban over that population: rule 2 counts gov's prefix
  before a kit or a loose file, rule 3 counts `<kit>/<file>` under any literal lead, and only the
  tokens `tools/check-install-prefix.sh#DRAINED` names count nothing. Rev-7's bare readers would red
  `install-prefix (shipped surface)` once per row whose reader is not `none` (DERIVED from §4's census:
  every member but `bounded-fanout`). Options: (a) `reader` is `none`, a tracked repository path
  outside the tool root, or `{prefix}/<path>`, resolved against this kit's own tool root, the parent of
  `tools/memory-tree/tree_lib.py#kit_rel`, the tracked-path refusal applied to the resolved path; (b)
  the registry moves under `<MEMORY_ROOT>/project/`, outside the ban, as PLAY-dOrderedCharter-72 moved
  `positional-refs.txt`; (c) a `{kit, file}` pair per row. (a) uses a token the ban already drains, is
  one substitution in `read_marker_words`, and names the same `<home>/<file>` that
  TOOL-dLinkedLibrary-48 resolves through the install; (b) takes gov's vocabulary out of the shipped
  kit, which unit 48's §3 keeps as `engine`, so an adopter would receive no rows; (c) widens the row
  schema by a field and leaves a reader at the tool root, `check-kit-versions.sh`, with no kit to name.
  The builder's draft built (a) and its probes held AC1 to AC9. TOOL-dLinkedLibrary-48's S1 still
  spells a reader `tools/<home>/<file>`, which this pick retires: its `{prefix}/<home>/<file>` is
  the same split, owed to unit 48 at its own revision. Recommendation (a). RESOLVED (agent, 2026-12-05, delegated): (a). options: (a) > (c) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, from the packet's Items 12, the brief's I13, scout B's row 12 and
  census, every word re-counted and its reader verified at base `5fede642`.
- rev-2 · 2026-10-26 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-40, TOOL-dLinkedLibrary-48, TOOL-dLinkedLibrary-52, promoted from the round-1 spec audit of the 25 unit specs; nothing else moved.
- rev-3 · 2026-10-27 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-62, promoted from the spec audit of units 37 to 53; nothing else moved.
- rev-4 · 2026-10-28 · §2 precondition and S3 · §3 Edges · §6 AC7 · §10 · re-grounded on
  TOOL-dGroundRules-1 §4 and PLAY-dOrderedCharter-19 S2, by the cross-check record
  `2026-10-28-build-TOOL-dLinkedLibrary-1-parents-crosscheck`, row 38: `check_marker_words` calls
  memory-tree's own `record_extract.extract_marker`, never the playbook kit's `read_namespaces`, and AC7
  reds a read through it.
- rev-5 · 2026-12-03 · §2 precondition and S3 · §3 Edges · §6 AC7 · §7 · §8 F4 added, open · §10 · the leg line gains `branch-guard self-test`, whose guard `tools/memory-tree/check-memory-hygiene.sh` trips; the extractor is stated as built, the playbook kit's `tools/playbook/record_extract.py#extract_marker`, out of memory-tree's import reach; how the check reaches it is the open fork F4, and AC7 now reds an import-time reach or a second reach in place of grepping for an in-kit call, by the brief 2026-12-03-prompt-TOOL-dLinkedLibrary-1-reground-brief and the record 2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck, rows 16.
- rev-6 · 2026-12-03 · §9 · the rev-5 line cites the extractor by its tracked path, `tools/playbook/record_extract.py#extract_marker`; nothing else moved, by the brief 2026-12-03-prompt-TOOL-dLinkedLibrary-5-gate-reds-brief.
- rev-7 · 2026-12-05 · §1 · §2 precondition S1 S2 S3 S4 S5 S6 · §3 · §4 · §5 · §6 AC1 AC4 AC7 AC8 AC9 ·
  §7 · §8 F2 F3 F5 F6 · §10 · K1: the kit version bump moves to §3, since `tools/push-main.sh`'s head
  comment (TOOL-aMendedFleet-65) mints it at landing, so `check-memory-hygiene.sh` leaves Files touched
  and `branch-guard self-test` leaves §7; K2: every minted name was asked of the lexicon and none is
  refused or unruled, so `.lexicon.conf` stays out, §4's Inventory records each answer and S5 names
  `main` and `run_selftest`; K3: §4 gains The region factory, saying `annotations.py` reads no marker
  region and the census counts nothing in it, and AC8 observes that; K4: every code claim is re-read
  at HEAD `1bdcd8f33` and cited by symbol or blob-pinned line, the census is re-counted and marked
  DERIVED at 35 members, the fan-out readers re-cited at `check-verifier-fanout.js`, the
  `an-older-writer-mark` row dropped, F5 and F6 settled for the words HEAD added, F4 (a) written into
  §2 and S3, S6 added for the `kit.toml` row F4 already named and the `help/tags.md` row that does
  cover markers, by the brief 2026-12-05-prompt-TOOL-dLinkedLibrary-12-revision-brief.
- rev-8 · 2026-12-05 · §2 S1 S5 · §3 Edges · §4 · §5 · §6 AC1 AC4 · §7 · §8 F7 added, resolved · §10 ·
  D1: a reader under the tool root is spelled `{prefix}/<path>` and resolved against the kit's tool
  root, stated in S1, §4's census note and registry row, §5's risks, AC1, AC4 and the
  TOOL-dLinkedLibrary-48 edge, settled as F7 (a), and §7 names `install-prefix (shipped surface)`; D2:
  `read_tracked_paths` and `build_scratch_tree` join S1, S5 and §4's Inventory, the build mints no name
  beyond it, and the selftest's scratch base is `history_store.py`'s `build_scratch_dir`, since the
  draft's swallowed `rmtree` reds `cleanup posture (a tree removal that swallows its error)`, which §7
  now names; by the brief 2026-12-05-prompt-TOOL-dLinkedLibrary-12-divergence-brief.

## 10. Reuse audit

The seams extended are TOOL-dTotalRecall-9 S1's `extract_marker`, the playbook kit's
`tools/playbook/record_extract.py#extract_marker`, the function its `marker` namespace row names,
reached through `tools/memory-tree/record_find.py#load_tag_index` as §8 F4 picks, so this unit adds
members and a check and no second scan; and the both-ways registry check
`tools/memory-tree/gotchas.py#check_invariant` and `tools/memory-tree/gotchas.py#load_leg_names`
already make for a token against a declared set, whose refusal shapes S1 and S3 follow. A reader's
spelling extends the install-prefix ban's drained render token `{prefix}/`, resolved by
`tools/memory-tree/tree_lib.py#kit_rel`, and the selftest's scratch base is the kit's
`tools/memory-tree/history_store.py#build_scratch_dir`, the carried `remove_tree_py` block, never a
new teardown.
`python tools/codebase-map/reuse_lookup.py "refuse a comment marker word that no registry
declares"` ranked name stems (`declares` in `gotchas.py`, two refusal classes, `declared_list`); none
reads a marker vocabulary, so no existing seam fits the member registry, and S1 adds it beside the
module that grades the other annotation arms. The region factory, `tools/lib/region.py`, reads a
marker line and a pair of them, not a word inside a line, so it is not this check's seam (§4). Scout B
counted 19 words and 2 fragments over `tools` and `skills` at base `5fede642` (PINNED); over every
tracked file outside `memory/` at HEAD the count is §4's. The recall query returned scout B's row 12,
TOOL-dTotalRecall-9 S1, and the annotations research's census naming the `gov:root-fixture` comment
of `.githooks/pre-commit`, now at `.githooks/pre-commit@2f5585c78fd8:131`.

Recall terms used: `python tools/memory-recall/query.py "which gov: marker words exist and which check reads each one" --terms "gov: marker namespace extract_marker marker.word registry unregistered word conf-allow argv-begin fixed-verifiers literal-python"`
