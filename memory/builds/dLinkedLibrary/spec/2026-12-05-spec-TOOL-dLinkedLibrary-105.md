# TOOL-dLinkedLibrary-105 — a bug class's anchors marked as where it bit: a record-path anchor ranked last, each item's bit at, and a class that can never fire red

**Status:** CLOSED · rev-1 · 2026-12-06 · node d · Tier-2 · base 5fede642 · streams tooling · order 9 · advances TOOL-dLinkedLibrary-26

**Carries:** cl-dClosedLoop-0261@6566da73 part 2/3

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-06-build-TOOL-dLinkedLibrary-105-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dLinkedLibrary-105-acceptance-ledger.md) | journal | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-112 TOOL-dLinkedLibrary-113 TOOL-dLinkedLibrary-114 TOOL-dLinkedLibrary-115 TOOL-dLinkedLibrary-116 TOOL-dLinkedLibrary-117 |
| [2026-12-06-prompt-TOOL-dLinkedLibrary-105-build-brief.md](../prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-105-build-brief.md) | journal | — |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |

<!-- /gen:spec-records -->

## 1. Goal

A class's anchors are the backticked path-like tokens of its body (`tools/memory-tree/gotchas.py#ANCHOR_RE`),
and the checklist ranks a selected class by how specifically its best anchor names a changed path
(`tools/memory-tree/gotchas.py#derive_anchor_tier`). An anchor under the memory root is ranked like a
product path, so a build's later reviews, which touch that build's own records, meet the classes it
filed at `path` tier: the self-anchoring the gotchas research measured (gap-mem-45). At `165108ea`, 87
class records (PINNED) carry an anchor under `memory/`. The night pass two's point 6 (the owner's NT-25)
marks a class's anchors as where it bit, never what triggers it (gap-mem-14). This unit ranks a
record-path anchor last in a tier of its own, says on each checklist item which anchor ranked it, heads
the INDEX column `Bit at`, and reds a class that can never be selected. It is the second part of the
clause TOOL-dLinkedLibrary-24 split (that spec's §8 F8), and its fork is that spec's §8 F3.

## 2. Scope (IN)

Build-run precondition: TOOL-dLinkedLibrary-24's `derive_gate_status`, which S4 reads.

- **S1** — The tier. `TIER_NAMES` (`tools/memory-tree/gotchas.py#TIER_NAMES`) gains `record` after
  `basename`. `derive_anchor_tier` (`tools/memory-tree/gotchas.py#derive_anchor_tier`) takes the memory
  root `m` and returns the `record` index for an anchor under `<m>/`, before its other arms. Membership
  stays `selectable`'s (`tools/memory-tree/gotchas.py#selectable`), so every class stays selectable and
  only the order moves; a class anchored on a tool path and on a record ranks by the tool path. The
  header line `# by anchor specificity:` prints the fourth count. Observed by AC1.
- **S2** — Where it bit. `cmd_for_paths` (`tools/memory-tree/gotchas.py#cmd_for_paths`) keeps the anchor
  that ranked each class, and each item's first line ends ` · bit at <anchor>`, in the full form and the
  one-line form alike. The review harness reads an item's text whole (`parseChecklist` in
  `tools/workflows/tier2-review.template.js`) and counts items by their `- ` lines, so neither moves.
  Observed by AC1.
- **S3** — The INDEX heading. `render` (`tools/memory-tree/gotchas.py#render`) heads the anchor-count
  column `Bit at` in place of `Anchors`, and `memory/gotchas/INDEX.md` is re-rendered in the same commit.
  Observed by AC3.
  **Readers:** by name: `tools/memory-tree/gotchas.py`, which spells the header row, and
  `memory/gotchas/INDEX.md`, its render · by value: NO VALUE READERS — check 17 compares the whole
  render byte for byte, and no tool under `tools/` reads the column.
- **S4** — A class that can never fire. In `cmd_check` (`tools/memory-tree/gotchas.py#cmd_check`), a
  class that is not universal, whose every anchor selects no tracked path, and whose status
  (`derive_gate_status`, TOOL-dLinkedLibrary-24 S2) is not `gated`, is red under check 19, naming the
  class. A gated class is exempt, since it leaves every checklist anyway. The one-line advisory for a
  dead anchor beside a live one stays as `scan_dead_anchors`
  (`tools/memory-tree/gotchas.py#scan_dead_anchors`) reports it. Observed by AC2.
- **S5** — The prose. The bug-class catalogue's anchor paragraph
  (`tools/memory-tree/HYGIENE.template.md@8480e3ec308c:1029`) says a class's anchors record where it
  bit and order a review's list, never what triggers it, and that a record-path anchor ranks last. Check
  entry 19 (`tools/memory-tree/HYGIENE.template.md@8480e3ec308c:454`) states S4's red.
  `memory/HYGIENE.md` is the render. Observed by AC4.

## 3. Non-goals (OUT)

- The gate status, its check and the checklist cut: TOOL-dLinkedLibrary-24's.
- Anchors read only from `## Where it bit`: rejected at TOOL-dLinkedLibrary-24 §8 F3, since it drops the
  product paths that order a review's list.
- The checklist's budget, `CHECKLIST_FULL_BUDGET`: unchanged; the `record` tier is cut by it like any
  other tier.
- Rewriting a record's anchors: no record changes, and the population S4 would red is empty at
  `165108ea` (AC2).

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-24` — `derive_gate_status`, which S4 reads to exempt a gated class

## 4. Design

### The order

| Anchor | Admitted by `selectable` | Tier |
|---|---|---|
| the changed file, whole or a trailing suffix of two or more segments, outside the memory root | yes | `path` |
| a leading directory of the changed file, outside the memory root | yes | `directory` |
| any other admitted pair outside the memory root | yes | `basename` |
| any anchor under `<MEMORY_ROOT>/` | yes | `record` |

A class takes its best tier over its anchors, as today, so a record anchor only ever lowers a class
that has nothing better.

### An item

```text
- [ ] node-check-is-not-a-syntax-gate (path) · bit at tools/workflows/check-workflow-syntax.js
      node --check exits 0 on a file whose parse fails, because module auto-detection retries the parse
      and swallows the failure, so a gate built on it cannot go red
      memory/gotchas/node-check-is-not-a-syntax-gate.md
```

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `record` | fourth entry of `TIER_NAMES` | none |
| `Bit at` | INDEX column heading | none |
| `bit at` | checklist item suffix | none |

### Migration

An adopter's checklist gains the suffix and the fourth count, and its INDEX the heading, on its next
`--write`. A catalogue holding a class whose anchors are all dead reds where it was advisory; the
remedy is an anchor that selects a tracked path, or `universal: true`.

### Rollout

One pass at order 9, after TOOL-dLinkedLibrary-24 and after the units at orders 6 to 8 that also edit
`tools/memory-tree/gotchas.py`, so no parallel group shares that file.

### Files touched (estimate)

- `tools/memory-tree/gotchas.py`: S1 to S4
- `memory/gotchas/INDEX.md`: re-rendered
- `tools/memory-tree/HYGIENE.template.md`, `memory/HYGIENE.md`: S5
- `tools/memory-tree/check-memory-hygiene.sh`: `KIT_MEMORY_TREE_VERSION`

### Alternatives rejected

- **A record anchor dropped from selection.** It would leave a class filed against a record unselectable
  where that record is its only anchor; ordering keeps it on the list.
- **A record anchor ranked last within its own specificity tier.** It still meets a later review at
  `path` tier ahead of any `directory` class from the product.

## 5. Production-readiness checklist

- security — N/A — no write path, input or surface is added; the checker reads the tracked tree.
- perf / scale — one prefix test per anchor; no new git call.
- error / empty / loading states — a selection with no record anchor prints `0 record` in the header.
- observability — each item's `bit at`, and check 19's red naming the class.
- risks — S4 reds an adopter catalogue whose classes are all-dead, an adopter contract change the kit
  version bump announces.
- testing — AC1 to AC4 by a pass; the arm of §7 at the close.
- migration — §4.
- user docs — no page under `help/` covers bug classes.

## 6. Acceptance criteria

- **AC1** — When `python tools/memory-tree/gotchas.py --for-paths` selects two scratch classes, one
  anchored only on a build record under the scratch tree's memory root and one on a tool path, the second
  is listed first, the first at tier `record`, and each item's first line ends `· bit at <anchor>`.
  Red when: a record-path anchor ranks at `path` tier, or an item lacks its `bit at`.
- **AC2** — When a scratch class's only anchor selects no tracked path, `gotchas.py --check` exits 1
  naming it under check 19, and the same class marked `gated` passes; at the pass tip `--check` exits 0.
  Red when: a class that can never be selected passes, or a gated one reds.
  figure: PINNED, no such class at `165108ea`.
- **AC3** — When `grep -c "| Class | Kind | Bit at | Universal | Description |" memory/gotchas/INDEX.md`
  runs at the pass tip, it prints 1, and `gotchas.py --check` reports no stale INDEX.
  Red when: the heading is unchanged, or the INDEX is stale.
- **AC4** — When `grep -n "where it bit" tools/memory-tree/HYGIENE.template.md memory/HYGIENE.md` runs,
  both files say the anchors record where a class bit and never what triggers it, and state check 19's
  red identically.
  Red when: the catalogue is silent on it, or the render differs.

## 7. Gates

`gotchas selftest` · `memory hygiene` · `kit/dogfood doc parity` · `recall floor` · `recall floor arms` · `policy fixtures` · `kit version markers` · `spec tokens (a spec's own names resolve)` · `branch-guard self-test`

New arm: tools/memory-tree/gotchas.py · covers AC1 AC2 · its selftest's scratch catalogue, the failing cases a record-path anchor at `path` tier, an item with no `bit at` and an all-dead class passing · none

## 8. Open questions

none — the anchor fork is TOOL-dLinkedLibrary-24 §8 F3, resolved (b), and this unit builds that pick.

## 9. Revision log

- rev-1 · 2026-12-05 · initial draft, split from TOOL-dLinkedLibrary-24 rev-3's S6, S9's check 19 half,
  AC7 and AC8 by that spec's rev-4 §8 F8, under the brief
  2026-12-05-prompt-TOOL-dLinkedLibrary-24-revision-brief item R5, each claim re-read at `165108ea`.

## 10. Reuse audit

The seams extended are `derive_anchor_tier` (`tools/memory-tree/gotchas.py#derive_anchor_tier`), which
gains a tier rather than a second matcher beside `selectable`; `cmd_for_paths`
(`tools/memory-tree/gotchas.py#cmd_for_paths`), the one selection path, where the suffix is printed;
`render` (`tools/memory-tree/gotchas.py#render`) for the heading; and check 19's arms in `cmd_check`
beside `scan_dead_anchors` (`tools/memory-tree/gotchas.py#scan_dead_anchors`). `python
tools/codebase-map/reuse_lookup.py "derive whether a bug class is gated by running its leg on a planted
case"`, re-run at `165108ea` for the parent unit, found no anchor-ordering seam outside `gotchas.py`.

Recall terms used: `python tools/memory-recall/query.py "how is a bug class's gate status derived and when does it leave the review checklist" --terms "gotcha gate status gated ungated planted case leg manifest left-shift second occurrence checklist check_ungated derive_gate_status"`
