# TOOL-dWellOiledMachine-79 — the spec audit's 49 medium and low findings, batched: capability rows, pack shapes, launch environment, registries, renders and the records that miscount

**Status:** CLOSED · rev-9 · 2026-12-17 · node a · Tier-2 · base 33b221189 · streams tooling · order 63 · advances TOOL-dWellOiledMachine-62

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 |
| [2026-10-27-build-TOOL-dWellOiledMachine-79-deviation-791.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-79-deviation-791.md) | deviation | — |
| [2026-10-27-build-TOOL-dWellOiledMachine-79-deviation-792.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-79-deviation-792.md) | deviation | — |
| [2026-10-28-build-TOOL-dWellOiledMachine-79-deviation-793.md](../build/2026-10-28-build-TOOL-dWellOiledMachine-79-deviation-793.md) | deviation | — |
| [2026-12-16-build-TOOL-dWellOiledMachine-79-acceptance-ledger.md](../build/2026-12-16-build-TOOL-dWellOiledMachine-79-acceptance-ledger.md) | journal | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-79-deviation-1578.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-79-deviation-1578.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-79-deviation-1579.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-79-deviation-1579.md) | deviation | — |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-126 |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-reground.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-90 |
| [2026-12-16-prompt-TOOL-dWellOiledMachine-79-1-prompt-writer.md](../prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-79-1-prompt-writer.md) | log | — |
| [2026-12-16-prompt-TOOL-dWellOiledMachine-79-2-spec-writer.md](../prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-79-2-spec-writer.md) | log | — |
| [2026-12-16-prompt-TOOL-dWellOiledMachine-79-3-prompt-writer.md](../prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-79-3-prompt-writer.md) | log | — |
| [2026-12-16-prompt-TOOL-dWellOiledMachine-79-4-spec-writer.md](../prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-79-4-spec-writer.md) | log | — |
| [2026-12-16-prompt-TOOL-dWellOiledMachine-79-rev8-brief.md](../prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-79-rev8-brief.md) | journal | — |
| [2026-12-16-prompt-TOOL-dWellOiledMachine-79-rev9-brief.md](../prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-79-rev9-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dWellOiledMachine-63-spec-audit.md](../reviews/2026-10-27-review-TOOL-dWellOiledMachine-63-spec-audit.md) | spec-audit | TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-64 |
| [2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md) | diff-review | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 TOOL-dWellOiledMachine-975 TOOL-dWellOiledMachine-976 TOOL-dWellOiledMachine-977 TOOL-dWellOiledMachine-978 TOOL-dWellOiledMachine-979 TOOL-dWellOiledMachine-980 TOOL-dWellOiledMachine-981 TOOL-dWellOiledMachine-982 TOOL-dWellOiledMachine-984 TOOL-dWellOiledMachine-990 TOOL-dWellOiledMachine-991 TOOL-dWellOiledMachine-992 TOOL-dWellOiledMachine-993 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of this build, round 1
(`memory/builds/dWellOiledMachine/reviews/2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md`),
exited BOUNDED with 49 confirmed findings below HIGH. BUILD-METHOD M4 promotes every one of them,
batched into ONE unit, and this is that unit. It closes, by report id:

- MEDIUM (37): 4, 7, 8, 9, 10, 11, 12, 13, 14, 16, 17, 18, 19, 20, 21, 30, 31, 32, 33, 39, 41, 42,
  45, 48, 51, 52, 53, 54, 55, 56, 57, 61, 65, 66, 67, 69, 70.
- LOW (12): 22, 23, 24, 25, 26, 27, 36, 37, 40, 43, 44, 58. Findings 27 and 43 are one report item,
  L6, and each keeps its own scope item here.

Each finding takes the fix its skeptic judged SOUND, or the skeptic's corrected fix where the report
marks the finder's UNSOUND (findings 12, 37, 39, 67). The findings land on many units, so this unit
repairs none in particular and sits after every unit of the build. One unit, not two: the write sets
of the 49 fixes meet in `tools/runtime/kit.toml`, `tools/runtime/harness.py`
and the claude-code capability table, so no split into two disjoint halves exists under M6.

The first pass (894f2c84d, 35022dc27) built every item it could build as written. Rev-8 re-specs the
rest against the tree at 35022dc27 for the second pass, and adds S50, the node salt's upgrade step,
and S51, the stale parity comments.

## 2. Scope (IN)

Each item names its finding and the unit or spec it lands on. Every spec this batch corrects is
CLOSED, and a CLOSED spec is frozen (P19): a correction of its text is recorded in the item that
names it, and no file of that spec changes. Each item ends with its mark: **built in pass 1**,
**met at base** (pass 1 found it holding and changed nothing), **record** (nothing to build), or
**to build in pass 2**. The second pass builds only the last.

- **S1** — Finding 4 (M1), on TOOL-dWellOiledMachine-36. `derive_conformance_rows`
  (`tools/runtime/conformance.py`) measures `prompt-submit`: the live arm's scratch repository gains a
  `UserPromptSubmit` probe hook logging its payload, and the row reads `yes` when the probe fired with
  the prompt field, else `no`, through the one derivation the replay arm shares. Observed by AC1.
  **Mark:** built in pass 1; the replay over a recorded launch is TOOL-dWellOiledMachine-90's (§3).
- **S2** — Finding 7 (M2), on TOOL-dWellOiledMachine-12 S10 and -23 S6. `reattach-cap-bytes` and
  `session-start-output-cap` join `CAPABILITY_NAMES` (`tools/runtime/harness.py`); the
  `reattach-cap-bytes` row is written `unmeasured`, its documented figure kept as a pinned comment
  beside `CARD_CAP_BYTES` in `tools/runtime/session_binding.py`, where 12 S10 already reads a missing
  row as `CARD_CAP_BYTES` alone. Observed by AC2.
  **Mark:** met at base.
- **S3** — Finding 8 (M3), on TOOL-dWellOiledMachine-10 S5. check-wiring's session arm reads the
  `on-failure` row through `python <runtime>/harness.py --read claude-code on-failure <version>`, a
  verb `harness.py` gains over `read_capability`, and prints
  `hook-failure — closed · onFailure ignored by <version>` when it reads `no` or `unmeasured`.
  Observed by AC3.
  **Mark:** built in pass 1.
- **S4** — Finding 9 (M4), on TOOL-dWellOiledMachine-11 S6. `enqueue_commit`
  (`tools/runtime/commit_queue.py`) calls `check_act_ready <act>` first for a commit bound to an act and
  refuses `commit — refused · <act> · session pending`. The binding writer is not gated: the binding
  never holds a session id (TOOL-dWellOiledMachine-39), so its readiness is not the act's. Observed by
  AC4.
  **Mark:** built in pass 1.
- **S5** — Finding 10 (M5), on TOOL-dWellOiledMachine-33 S1, S2. `derive_gov_trailers`
  (`tools/runtime/commit_keys.py`) takes `Gov-Item` and `Gov-Session` from the act record
  (TOOL-dWellOiledMachine-32 S2, its `item` and `session`) and `Gov-Unit` from the act's named call
  (TOOL-dWellOiledMachine-7 S1), never from the binding, which carries neither. Observed by AC5.
  **Mark:** met at base.
- **S6** — Finding 11 (M6), on TOOL-dWellOiledMachine-35 S1, S2. `tools/runtime/session_node.py` joins
  an act record on its `session` field (committed `Session`), never `harness-session`, and names the
  minter `derive_act_id`. Observed by AC6.
  **Mark:** met at base.
- **S7** — Finding 12 (M7), on TOOL-dWellOiledMachine-33 S6, the skeptic's corrected fix.
  `read_node_salt` reads the salt through `read_secret_ref("node_salt")`
  (`tools/runtime/secret_scan.py`, TOOL-dWellOiledMachine-17 S4), so it resolves env
  `GOV_SECRET_NODE_SALT`, target `gov:node_salt` and libsecret `name node_salt`; first use creates it
  through a new `write_secret_ref(name, value)` in `secret_scan.py` under the same grammar; 33 S6's
  `CredReadW`, `CredWriteW` and `secret-tool` calls are deleted. Observed by AC7.
  **Readers:** by name: READER NOT IN TREE — `commit_keys.py`, `read_node_salt` and `GOV_NODE_SALT` are
  TOOL-dWellOiledMachine-33's, unbuilt at HEAD, re-pointed here. by value: `write_binding`'s caller, which passes the
  salt-derived digest (TOOL-dWellOiledMachine-39 S1), unchanged in form.
  **Mark:** built in pass 1; S50 carries a salt stored under the old name.
- **S8** — Finding 13 (M8), on TOOL-dWellOiledMachine-8 S3, S4. The returns pack becomes class `refuse`
  with one refusal row `return-unusable` (actor `self`, `remedy-call` `none`, remedy "end with one
  StructuredOutput within the return cap"); a hold prints `{"decision":"block","reason":…}` ending
  `rule — return-unusable` on stdout, which holds a `SubagentStop`, where exit 2 of a `record` pack
  never could. The count of holds and the refusal at `roles.retries` stand. Observed by AC8.
  **Mark:** built in pass 1.
- **S9** — Finding 14 (M9), on TOOL-dWellOiledMachine-8 AC4. The correction, recorded here: 8 AC4
  reads S29's parity row, whose population the row derives, and pins no count of five files.
  NOT OBSERVED — a record of a CLOSED spec's correction; no file changes.
  **Mark:** record.
- **S10** — Finding 16 (M10), on TOOL-dWellOiledMachine-60 S7 and -41 S4. A unit branch's push is
  fenced on the unit lease its holder holds, as the build branch's is fenced on the build lease. At
  35022dc27 the fence verb takes `build <slug>` alone
  (`tools/unattended/unattended.sh@c7b88664bc98:20941`), and `write_return_commit`
  (`tools/runtime/commit_queue.py#write_return_commit`) pushes a `gov/<build>/<unit>` branch outside
  any fence. Three edits:
  - The driver. The `--lease fence` arm admits `unit <slug> <id>` beside `build <slug>` and refuses
    any other shape as today, its refusal line and the usage line (`:52`) naming both forms.
    `write_fence_beat` (`tools/unattended/unattended.sh#write_fence_beat`) takes `<kind> <slug> [<id>]`:
    it derives the ref through `derive_lease_ref <kind> <slug> <id>`, and keys `check_claim_writable`
    by the lease name `run_lease_verb` keys a write by (`:4944`), the slug for a build lease and the
    ref tail `<slug>/unit/<id>` for a unit lease. The run-state file stays the slug's, and its lines,
    `--after` and exits are unchanged.
  - The queue. `read_build_fence(repo, build, unit=None)`
    (`tools/runtime/commit_queue.py#read_build_fence`) runs `--lease fence unit <build> <unit>` where
    `unit` is given, and accepts the fence line naming `refs/gov/leases/<build>/unit/<unit>`.
    `run_build_push` gains `unit=None` and passes it through.
  - The caller. `write_return_commit` pushes a `gov/<build>/<unit>` branch with `build` and that
    `unit`. A `fence — none` answer, with no unit lease on the remote or leases off, pushes the branch
    alone, as 41 S4's push did. The module docstring's 41 S4 sentence says so.
  Observed by AC10.
  **Mark:** Moved to TOOL-dWellOiledMachine-992: no pass built it, and check 37 refuses a second pass.
- **S11** — Finding 17 (M11), on TOOL-dWellOiledMachine-42 AC1. The correction, recorded here: 42 AC1's
  grep for gov-session excludes the roles kit descriptor's upgrade row and its step program, the two
  places 42 S5 writes the name. NOT OBSERVED — a record of a CLOSED spec's correction; no file
  changes.
  **Mark:** record.
- **S12** — Finding 18 (M12), on TOOL-dWellOiledMachine-16 S3. `JOURNAL_CLASSES`
  (`tools/runtime/journal.py`) drops `secret-hit`, `deadline-passed`, `cycle` and `budget-spent`, which
  no unit writes. The correction, recorded here: spec 16's S3 and §3 name none of the four. Observed
  by AC12.
  **Readers:** by name: READER NOT IN TREE — `journal.py` and its `JOURNAL_CLASSES` are TOOL-dWellOiledMachine-16's,
  unbuilt at HEAD; spec 47's §3 edge naming the class is a CLOSED record and stays as written. by value: NO VALUE READERS — no line of the four classes
  is ever written, so no reader counts one.
  **Mark:** built in pass 1.
- **S13** — Finding 19 (M13), on TOOL-dWellOiledMachine-1's `runtime selftest` leg.
  `tools/runtime/selftest.py --modules` runs `python <m> --fixture` for every tracked
  `tools/runtime/*.py` whose source defines a `--fixture` flag, prints one line per module and refuses
  an empty population, and `--modules --list` prints that population without running it; the
  `runtime selftest` leg runs it, its argv edited in the leg's one declaration, its `[[gate_leg]]` row
  of `tools/runtime/kit.toml`, and rendered by `leg_factory.py --write` (TOOL-dWitnessedBar-11 S1,
  S2), and `tools/run-gates/selftest-budgets.txt` gains its row. Observed by AC13.
  **Mark:** built in pass 1.
- **S14** — Finding 20 (M14), on TOOL-dWellOiledMachine-37 S4. `launch_act` adds, after
  `derive_launch_env`'s filter, `GOV_ACT` (the act it minted), `GOV_SESSION_KIND`, `GOV_RETURN_KEY`
  where the work order carries one, and `GIT_COMMITTER_NAME` and `GIT_COMMITTER_EMAIL` from
  `derive_act_identity` (TOOL-dWellOiledMachine-39 S3). Observed by AC14.
  **Mark:** built in pass 1.
- **S16** — Finding 22 (L1), on TOOL-dWellOiledMachine-40 AC3. The commit queue's fixture pushes from
  clone `na` while `na` holds `push-main-active` and a 60-second stub bar runs, and requires the push to
  finish within 10 s printing `decision skip-nondefault`. Observed by AC16.
  **Mark:** built in pass 1.
- **S17** — Finding 23 (L2), on TOOL-dWellOiledMachine-23 S5. The session-start fallback in
  `manifest-check.sh` prints `next — none · unanswered · next verb did not answer in 10s`, unit 2's
  fence shape. Observed by AC17.
  **Mark:** built in pass 1.
- **S18** — Finding 24 (L3), on TOOL-dWellOiledMachine-32 S7. The `act` row of
  `tools/memory-tree/record-kinds.toml` carries `tag = "record.act"`. Observed by AC18.
  **Mark:** met at base.
- **S19** — Finding 25 (L4), on TOOL-dWellOiledMachine-1 AC6. The correction, recorded here: 1 AC6
  expects S3's unquoted `launch — refused · runtime.spawn-backend remote ·`. NOT OBSERVED — a record
  of a CLOSED spec's correction; no file changes.
  **Mark:** record.
- **S20** — Finding 26 (L5), on TOOL-dWellOiledMachine-13 AC4. `cadence.py` gains the verb
  `period <kind> --at <utc>`, printing `derive_period`'s key. Observed by AC20.
  **Mark:** built in pass 1.
- **S21** — Finding 27 (L6, with 43), on TOOL-dWellOiledMachine-17 §4. The correction, recorded here:
  TOOL-dWellOiledMachine-55 S7, not unit 20, builds `check_value`'s registry arm. NOT OBSERVED — a
  record of a CLOSED spec's correction; no file changes.
  **Mark:** record.
- **S22** — Finding 30 (M16), on TOOL-dWellOiledMachine-10 S14. The lander compares `core.hooksPath`
  with the trusted copy after normalising both through one function, `derive_abs_dir` in
  `tools/push-main.sh`: `cd` and `pwd -W` where the shell has it, else `pwd`, so `C:\…`, `C:/…` and
  `/c/…` spellings of one directory compare equal. Observed by AC22.
  **Mark:** built in pass 1.
- **S23** — Finding 31 (M17), on TOOL-dWellOiledMachine-4 S1 to S3. `write_intake` writes bytes,
  `text.encode("utf-8")`, and `read_intake` reads bytes and decodes, so a prompt's newlines are stored
  as typed on every node. Observed by AC23.
  **Mark:** built in pass 1.
- **S24** — Finding 32 (M18), on TOOL-dWellOiledMachine-1 S4. The spike's live arm
  (`tools/runtime/spike.py`) launches each case under an environment carrying none of
  `policy.SETTINGS_VARS`, `CLAUDE_PROJECT_DIR`, the `CLAUDE_CODE_*` keys or the `MESSAGING_*` keys,
  the filter `run_live_session` applies, and records the child's environment keys in each case's
  `case.toml`. Observed by AC24.
  **Mark:** built in pass 1.
- **S25** — Finding 33 (M19), on TOOL-dWellOiledMachine-37 S4. Every `LAUNCH_ENV_ALLOW` entry is spelled
  upper case and the filter compares names upper-cased, so `SYSTEMDRIVE` survives on Windows. Observed
  by AC25.
  **Mark:** built in pass 1.
- **S26** — Finding 36 (L7), on TOOL-dWellOiledMachine-10 §4. The correction, recorded here:
  `.claude/settings.json` held 13 commands across 6 events (§4 Evidence). NOT OBSERVED — a record of
  a CLOSED spec's correction; no file changes.
  **Mark:** record.
- **S27** — Finding 37 (L8), on TOOL-dWellOiledMachine-15 §4, the skeptic's corrected fix. The
  correction, recorded here: no clock-offset correction code exists, and
  `git grep -i -n "skew\|clock offset\|remote time" -- tools .githooks` hits only comments about other
  skews: kit-version skew in check-wiring, runner and table skew in run-gates, blame-time skew in
  drift-audit, and commit-time windows in runlog. NOT OBSERVED — a record of a CLOSED spec's
  correction; no file changes.
  **Mark:** record.
- **S28** — Finding 39 (M20), on TOOL-dWellOiledMachine-11 S6, -45 S2 and -9 §8 F1, the skeptic's
  corrected fix. One arrival-order ticket queue, `tools/runtime/tickets.py` with `add_ticket`,
  `read_queue` and `remove_ticket`, extracted from `commit_queue.py`; `commit_queue.py` and
  `slots.py` both use it and keep no ticket code of their own. The bash turnstile in `run-gates.sh`
  stays separate. The correction, recorded here: spec 9's F1 and spec 11's F3 name this module as the
  one queue each unit uses. Observed by AC28.
  **Readers:** by name: READER NOT IN TREE — `commit_queue.py` and `slots.py` are TOOL-dWellOiledMachine-11's and -9's,
  unbuilt at HEAD, their own ticket functions deleted and re-pointed here. by value: NO VALUE READERS —
  the queue order is held by one process and read by no other.
  **Mark:** built in pass 1.
- **S29** — Finding 40 (L9), on TOOL-dWellOiledMachine-8 S9. `PARITY_ROWS`
  (`tools/lib/resolve-python.test.sh:167-186`) gains the row
  `gov_returns_js|$ROOT/<runtime>/returns-block.js|<runtime>/returns-block`, and `blk()` and the copy
  glob widen to a `// >>>` marker and `*.js`. `returns.py --check-block` and the leg
  `runtime returns block parity`, its `[[gate_leg]]` row of `tools/runtime/kit.toml`, are deleted and
  the manifest re-rendered by `leg_factory.py --write`. Observed by AC29.
  **Readers:** by name: the leg's declaration and its render in `tools/gate-legs.json`, and READER NOT IN TREE for `returns.py`
  (`--check-block`), TOOL-dWellOiledMachine-8's, unbuilt at HEAD, each removed here. by value: NO VALUE READERS — the leg's verdict is read only by
  the runner.
  **Mark:** built in pass 1; S51 re-words the comments that still name the leg.
- **S30** — Finding 41 (M21), on TOOL-dWellOiledMachine-23 S6. `derive_conformance_rows` gains a
  `session-start-output-cap` case (live: a scratch repository whose SessionStart hook prints a
  32768-byte map; replay: a recorded transcript under `tools/runtime/fixtures/conformance/`), written
  through 36 S4's `--write`; `tools/runtime/measure_hook_cap.py` is deleted. Observed by AC30.
  **Readers:** by name: `tools/gate-legs.json`, and READER NOT IN TREE for the runtime kit's descriptor,
  its hook-cap fixtures leg and the conformance module, TOOL-dWellOiledMachine-1's, -23's and -36's,
  unbuilt at HEAD, each removed or re-pointed to the conformance module. by value: NO VALUE READERS —
  the session-start cap is read through `read_capability`, unchanged in form.
  **Mark:** met at base.
- **S31** — Finding 42 (M22), on TOOL-dWellOiledMachine-10 S6, -12 S3, -16 S4 and -24 S1. Every Python
  run from a pack or a JavaScript producer goes through `bash <prefix>/runtime/pyrun.sh <script>`
  (TOOL-dWellOiledMachine-8 S3): `dispatch.js`'s `hook-failure` write, the session-binding fragment's
  command, the JavaScript journal producers and `map-reads.js`. Observed by AC31.
  **Mark:** built in pass 1.
- **S32** — Finding 43 (L6, with 27), on the §3 edges of specs 57, 4, 13, 29, 16 and 17. The
  correction, recorded here: the scan_secrets consumes-from edge of specs 57, 4, 13 and 29 names
  TOOL-dWellOiledMachine-16, whose `redaction.py` defines it; spec 16 mirrors the four as hands-off
  edges; and spec 17's hands-off rows name scan_values and read_secret_ref alone. NOT OBSERVED — a
  record of CLOSED specs' corrections; no file changes.
  **Mark:** record.
- **S33** — Finding 44 (L10), on TOOL-dWellOiledMachine-14 §10. The correction, recorded here: at base
  0689e7fa `tools/govkit/govkit.py` defined `resolve_tokens` at line 1233 and `target_context` at line
  1436 (§4 Evidence). NOT OBSERVED — a record of a CLOSED spec's correction; no file changes.
  **Mark:** record.
- **S34** — Finding 45 (M23), on TOOL-dWellOiledMachine-10 S3. `map_extractors.py`'s `harness-hooks`
  extractor reads `.claude/hook-packs.json` beside the settings file, keying each pack as
  `<event> <its hook script>` as it keys a settings hook today, so the five dossiers' claims stay
  live; the generated map is re-rendered. Observed by AC34.
  **Mark:** met at base.
- **S35** — Finding 48 (M24), on TOOL-dWellOiledMachine-34 S8. The four suites reading the health log
  at its old home by TAB position, `tools/run-gates/run-gates.test.sh`,
  `tools/run-gates/run-gates.turnstile.test.sh`, `tools/runtime/resume-tick.test.sh` and
  `tools/process-monitor/selftest.py`, read through `journal.py read --producer health`. Observed by
  AC35.
  **Mark:** met at base.
- **S36** — Finding 51 (M25), on TOOL-dWellOiledMachine-28 S4. `check-unattended.sh` drops its check-36
  exemption row for `resume-tick.sh` (`:4862`) and its check-32 scan of `$HERE/resume-tick.sh`
  (`:5779`), the moved files having left both populations, and says so in each check's comment.
  Observed by AC36.
  **Readers:** by name: `tools/unattended/check-unattended.sh`, the one file spelling both rows,
  edited here. by value: NO VALUE READERS — the rows feed only those two checks.
  **Mark:** built in pass 1.
- **S37** — Finding 52 (M26), on TOOL-dWellOiledMachine-28 §4. `memory/project/spawn-idiom-sites.txt`
  and `memory/project/substitution-fed-loops.txt` re-key every row naming a moved file to
  `tools/runtime/`, re-counting `resume-tick.sh`'s rows for the forwarder. Observed by AC37.
  **Mark:** built in pass 1.
- **S38** — Finding 53 (M27), on TOOL-dWellOiledMachine-28 §7. The correction, recorded here: 28's leg
  line names the routed-commits selftest leg. NOT OBSERVED — a record of a CLOSED spec's correction;
  no file changes.
  **Mark:** record.
- **S39** — Finding 54 (M28), on TOOL-dWellOiledMachine-1 S1. `WIRE-INTO-PROJECT.md` gains a runtime-kit
  adoption section naming `<prefix>/runtime/`, its adopter and the packs it wires. Observed by AC39.
  **Mark:** met at base.
- **S40** — Finding 55 (M29), on the legs specs 1, 2, 8, 11, 12, 20, 23 and 39 add.
  Each is declared once, the `[[gate_leg]]` row of `tools/runtime/kit.toml` its spec adds, holding
  every manifest key and the `enforces` that spec names (TOOL-dWitnessedBar-11 S1;
  PLAY-dOrderedCharter-7 S3 reds a leg with none); this pass declares any still missing with its
  spec's tag, a spec naming none being that spec's open question, and renders `tools/gate-legs.json`
  by `leg_factory.py --write`. `leg_factory.py` is not in the tree at this base, so until
  TOOL-dWitnessedBar-11 lands a hand edit of the manifest stands in, and the pass records it.
  `tools/govkit/subject-pins.tsv` is re-written by `govkit.py selfcheck --write`, and
  `memory/map/features/runtime.md` claims each leg under `gate-legs`. Observed by AC40.
  **Mark:** Moved to TOOL-dWellOiledMachine-992: no pass built it, and check 37 refuses a second pass.
- **S41** — Finding 56 (M30), on the catalogue edits of specs 1, 37, 44, 55 and 56.
  `.governance/policy.json` is re-rendered by `python tools/policy/policy.py mirror --write` after the
  last of them. Observed by AC41.
  **Mark:** built in pass 1.
- **S42** — Finding 57 (M31), on TOOL-dWellOiledMachine-12 §5 and -23 §5. The two paragraphs those
  units add to `skills/session-kickoff/SKILL.md` move to `help/runtime.md`, each leaving one pointer
  line, so the file is at or under its 18432-byte cap. Observed by AC42.
  **Mark:** built in pass 1.
- **S43** — Finding 58 (L11), on TOOL-dWellOiledMachine-2 S9. `tools/unattended/SKILL.template.md`
  folds the `--status` sentence into the `next.py` read, and its render
  `.claude/skills/unattended/SKILL.md` is at or under its gated limit row. Observed by AC43.
  **Mark:** built in pass 1; AC43 amended at rev-8.
- **S44** — Finding 61 (M32), on TOOL-dWellOiledMachine-4 S5. `intake.py hook` exits 1, a failed pack,
  when stdin does not parse or carries no `prompt` or no `session_id` key; only a present empty prompt
  writes nothing and exits 0. Observed by AC44.
  **Mark:** built in pass 1.
- **S45** — Finding 65 (M33), on TOOL-dWellOiledMachine-45 S8. settings-merge renders each dispatcher
  entry's `timeout` as the sum of its packs' `budget-ms`, in seconds, plus 10, since the dispatcher
  runs them in sequence. Observed by AC45.
  **Mark:** built in pass 1.
- **S46** — Finding 66 (M34), on TOOL-dWellOiledMachine-10 §4. The decision table and `dispatch.js`
  gain rows: `UserPromptSubmit`, refused by exit 2 or `{"decision":"block"}`, emitted unchanged, its
  `additionalContext` joined; `PostToolUse`, record and context only; `StopFailure` and `SessionEnd`,
  record only. Observed by AC46.
  **Mark:** built in pass 1.
- **S47** — Finding 67 (M35), on TOOL-dWellOiledMachine-58 S2 and -57 S2, the skeptic's corrected fix.
  Every `write_gov_ref` under `refs/gov/` runs the record door, which scans its payload, and two
  namespace groups gain a writer rule. Three edits:
  - The writer. The `gov_ref_sh` block's `write_gov_ref` (`tools/lib/gov-ref.sh#write_gov_ref`) runs
    `GOVREF_DOOR` for every ref under `refs/gov/` but `refs/gov/bar-red`, its one exempt row, written
    with its reason: the post-merge hook writes it from no session, and its payload is the bar's own
    verdict fields. The block's THE DOOR comment says so. The block is carried byte-identical in five
    files, and the edit lands in every one: `tools/lib/gov-ref.sh` (the canonical copy),
    `tools/unattended/unattended.sh`, `tools/run-gates/post-merge.sh`, `tools/memory-tree/gov-claim.sh`
    and `tools/runtime/bindings.sh`. The `gov_ref_sh` row of `PARITY_ROWS` reds a copy that differs
    (§7).
  - The door. `run_door` (`tools/memory-tree/gov_record.py#run_door`) judges every ref under
    `refs/gov/`, and only its first arm reads a session. `DOOR_NAMESPACES` gains `refs/gov/life/`
    and `refs/gov/attendance/`, under 58's session rule as today. `refs/gov/bindings/` and
    `refs/gov/decisions/` take the fleet-tag rule, `check_fleet_writer`: each judged commit's `node`,
    else its `fleet-tag`, equals the `--node` tag, else `cross-node`, and no `--node` is `no-node`.
    It reads no session, so the sessionless supervisor's binding write is admitted, as
    TOOL-dWellOiledMachine-63's node writer is. Every other ref under `refs/gov/` is scanned only.
    Each arm ends in `check_payload_shape`, which scans a ref outside mail and requests as population
    `lease`, unchanged.
  - The carriers. A carrier whose writes now meet the door wires `GOVREF_DOOR`, as
    `resolve_gov_door` does in the driver (`tools/unattended/unattended.sh#resolve_gov_door`).
    `gov-claim.sh` sets it beside its `GOVREF_RUNNER`, to its own directory's `gov_record.py door`.
    `bindings.sh`'s `write_binding` sets it to `$GOV_DOOR_SCRIPT door --node $GOV_DOOR_NODE`, both
    set by its caller `write_binding_sh` (`tools/runtime/supervise.py#write_binding_sh`) from
    `launch.resolve_kit_dir` and `profile.resolve_repo_fleet_tag`, and by `bindings.py`'s fixture for
    its clones (§8 F1). An unset variable leaves the array empty, which refuses `door — not wired`.
    The driver's `--register decision` record gains the key `fleet-tag`, `resolve_fleet_tag`'s.
    `post-merge.sh` writes only the exempt ref and wires none.
  The attendance entry's exact spelling is TOOL-dWellOiledMachine-84's (§3). Observed by AC47.
  **Mark:** Moved to TOOL-dWellOiledMachine-992: no pass built it, and check 37 refuses a second pass.
- **S48** — Finding 69 (M36), on TOOL-dWellOiledMachine-6 S4. On a non-zero `write_binding` the
  supervisor launches nothing, journals `act-launch` with `binding=failed <GOVREF_WHY>`, releases the
  act's slot reservation, and retries at a later beat. Observed by AC48.
  **Mark:** built in pass 1.
- **S49** — Finding 70 (M37), on TOOL-dWellOiledMachine-43 S2, S3. An unmeasured or absent
  `hook-hold-seconds` row reads as a hold of 0: the call is denied at once with the
  `admission — waiting` notice and the case is journaled, so the limit is never passed by a crash.
  Observed by AC49.
  **Mark:** built in pass 1.
- **S50** — The node salt's upgrade step, on S7. S7 moved the salt from the store names
  TOOL-dWellOiledMachine-33 S6 wrote, Credential Manager target `gov-node-salt` and libsecret
  `service gov key node-salt`, to `read_secret_ref("node_salt")`'s, so a node whose salt sits under
  the old name derives new digests at its first salted use. The upgrade step
  `runtime/node-salt-to-secret-ref`, program `tools/govkit/steps/node_salt.py`, carries the old entry
  to the new name additively. Its `[[upgrade]]` row in `tools/runtime/kit.toml` takes the shape of
  that file's two rows, its `up`, `down` and `witness` argv over `{target}` and `{prefix}`, with
  `surfaces = ["secret:node_salt"]` and `needs-target = true`. The step loads the target's runtime
  kit's `secret_scan.py` as `tools/govkit/steps/gov_session.py` loads its kit.
  - THE UP reads `runtime.secret-home` in the target. Under `os-keychain`, where
    `read_secret_ref("node_salt")` finds nothing and the old name holds a value, it writes that value
    through `write_secret_ref("node_salt", <value>)`, keeps the old entry, and prints
    `upgrade — node_salt carried from the old store name`. A new name already holding a value, or an
    old name holding none, writes nothing, exit 0. Under `env-injected` nothing is writable: where
    `GOV_NODE_SALT` is set it prints `upgrade — set GOV_SECRET_NODE_SALT to GOV_NODE_SALT's value`,
    exit 0.
  - THE DOWN writes nothing and exits 0. The up kept the old entry, so unit 33's reader still finds
    the same salt.
  - THE WITNESS exits 0 where the new name holds a value or the old name holds none, else 1.
  The old name is read by the step's one function `read_old_node_salt`: on Windows through
  `read_credential_manager("gov-node-salt")` (`tools/runtime/secret_scan.py#read_credential_manager`),
  elsewhere by `secret-tool lookup service gov key node-salt`. No value is printed, logged or written
  to a file. A `--fixture` flag runs AC50's cases. Observed by AC50.
  **Mark:** Moved to TOOL-dWellOiledMachine-992: no pass built it, and check 37 refuses a second pass.
- **S51** — The stale parity comments, on S29. A comment above the `gov_returns_js` block still names
  the `runtime returns block parity` leg, which S29 folded into a parity row, in five files:
  `tools/workflows/tier2-review.js`, `tools/workflows/tier2-review.template.js`,
  `tools/workflows/unattended-build.js`, `tools/workflows/unattended-build.template.js` and
  `tools/workflows/unattended-unit.js`. Each is re-worded to name what holds the block now, the
  `gov_returns_js` row of `PARITY_ROWS` in `tools/lib/resolve-python.test.sh`. A template and its
  render take the same words. Observed by AC51.
  **Mark:** Moved to TOOL-dWellOiledMachine-992: no pass built it, and check 37 refuses a second pass.

## 3. Non-goals (OUT)

- Every BLOCKER and HIGH of the report: TOOL-dWellOiledMachine-63 to -78, one unit each.
- The report's left-shift gates that are spec-set lints (a capability-coverage lint, a field-source
  lint, a pinned-count lint and their kin): each finding here is closed by its own criterion, and a
  lint over specs is a separate mechanism (M2).
- Re-measuring the spike's rows after S24: the code path is fixed and observed with a stub; a paid
  live run is the next measurement's.
- Any edit to a CLOSED spec: each correction is recorded in the item that names it (P19).
- The node salt's read-time fallback: S50 carries the salt at upgrade, and a node that never ran the
  step reads the old name only once TOOL-dWellOiledMachine-85 lands.

### Edges

- **consumes-from** `TOOL-dWellOiledMachine-1` — `launch.py`, `spike.py`, `selftest.py` and the `runtime selftest` leg (S13, S14, S24, S39, S40)
- **consumes-from** `TOOL-dWellOiledMachine-2` — the unattended Skill template's `next.py` read (S43) and its leg (S40)
- **consumes-from** `TOOL-dWellOiledMachine-4` — `intake.py`'s writer, reader and hook (S23, S44)
- **consumes-from** `TOOL-dWellOiledMachine-6` — `supervise.py`'s launch and binding write (S48)
- **consumes-from** `TOOL-dWellOiledMachine-8` — the returns pack, `pyrun.sh` and the `gov_returns_js` block (S8, S29, S31)
- **consumes-from** `TOOL-dWellOiledMachine-10` — `dispatch.js`, the session arm and the decision table (S3, S31, S46)
- **consumes-from** `TOOL-dWellOiledMachine-11` — `commit_queue.py`'s `enqueue_commit` and its tickets (S4, S28)
- **consumes-from** `TOOL-dWellOiledMachine-12` — `session_binding.py` and its pack (S2, S31, S42)
- **consumes-from** `TOOL-dWellOiledMachine-13` — `cadence.py`'s `derive_period` (S20)
- **consumes-from** `TOOL-dWellOiledMachine-14` — `harness.py` and `CAPABILITY_NAMES` (S2, S3)
- **consumes-from** `TOOL-dWellOiledMachine-16` — `journal.py`'s `JOURNAL_CLASSES` and its writer (S12, S31, S35)
- **consumes-from** `TOOL-dWellOiledMachine-17` — `secret_scan.py`'s `read_secret_ref` (S7)
- **consumes-from** `TOOL-dWellOiledMachine-20` — the leg it declares in `tools/runtime/kit.toml` (S40)
- **consumes-from** `TOOL-dWellOiledMachine-23` — the session-start fallback and `measure_hook_cap.py` (S17, S30, S42)
- **consumes-from** `TOOL-dWellOiledMachine-24` — `map-reads.js` (S31)
- **consumes-from** `TOOL-dWellOiledMachine-28` — the moved hooks, tick and suites (S35, S36, S37)
- **consumes-from** `TOOL-dWellOiledMachine-32` — the act record and its record-kind row (S5, S18)
- **consumes-from** `TOOL-dWellOiledMachine-33` — `commit_keys.py`'s trailers and node salt, and its old store names (S5, S7, S50)
- **consumes-from** `TOOL-dWellOiledMachine-34` — `journal.py read` (S35)
- **consumes-from** `TOOL-dWellOiledMachine-35` — `session_node.py` (S6)
- **consumes-from** `TOOL-dWellOiledMachine-36` — `derive_conformance_rows` (S1, S30)
- **consumes-from** `TOOL-dWellOiledMachine-37` — `derive_launch_env` and `LAUNCH_ENV_ALLOW` (S14, S25, S41)
- **consumes-from** `TOOL-dWellOiledMachine-39` — `derive_act_identity` and its leg (S14, S40)
- **consumes-from** `TOOL-dWellOiledMachine-40` — the commit queue's push fixture (S16)
- **consumes-from** `TOOL-dWellOiledMachine-41` — the unit holder's push and its unit lease (S10)
- **consumes-from** `TOOL-dWellOiledMachine-43` — `inflight.py admit` and its hold (S49)
- **consumes-from** `TOOL-dWellOiledMachine-44` — its catalogue edit (S41)
- **consumes-from** `TOOL-dWellOiledMachine-45` — `slots.py`'s tickets and the entry timeout (S28, S45)
- **consumes-from** `TOOL-dWellOiledMachine-55` — its catalogue edit (S41)
- **consumes-from** `TOOL-dWellOiledMachine-56` — its catalogue edit (S41)
- **consumes-from** `TOOL-dWellOiledMachine-57` — the token-shape scan at the door (S47)
- **consumes-from** `TOOL-dWellOiledMachine-58` — the door's namespaces and rules, and the `gov_ref_sh` block's door call (S47)
- **consumes-from** `TOOL-dWellOiledMachine-60` — `run_build_push`'s fence (S10)
- **hands-off** `TOOL-dWellOiledMachine-84` — S47's attendance entry, re-spelled as the exact ref `refs/gov/attendance` (finding 39)
- **hands-off** `TOOL-dWellOiledMachine-85` — S7's `read_node_salt`, which reads the old store names as a fallback and copies them across (finding 40)
- **hands-off** `TOOL-dWellOiledMachine-90` — S1's replay, S3's verb, S7's salt, S13's leg, S22's normaliser, S28's tickets, S31's population, S35's re-point, S36's rows, S47's scan and §7's legs (findings 4, 5, 6, 7, 11, 25, 26, 29, 31, 35, 37, 44, 47, 48, 65, 66, 67, 68, 69)
- **hands-off** `TOOL-dWellOiledMachine-94` — S34's `harness-hooks` extractor, which the batch re-points to the root table (finding 10)

## 4. Design

### Evidence

Each finding's evidence is its row of the report's appendix, which its skeptic re-read and confirmed;
the items cite the clause they correct. Probes re-run for this spec at base `0689e7fa`:

- `.claude/settings.json` holds 6 events and 13 commands (S26).
- `tools/lib/resolve-python.test.sh:167-186` holds `PARITY_ROWS`, and `blk()` matches `^# >>> ` only
  (`:221`) (S29).
- `tools/settings-merge.py:247` admits `node` and `bash` as interpreters only (S31);
  `tools/process-monitor/procmon-hook.js:117` spawns a bare `python` (S31's class).
- `tools/govkit/govkit.py:1233` defines `resolve_tokens` and `:1436` `target_context` (S33).
- `tools/unattended/check-unattended.sh:4862` exempts `resume-tick.sh\tpid: `, and `:5779` scans
  `$HERE/resume-tick.sh` (S36).
- `memory/project/spawn-idiom-sites.txt` and `memory/project/substitution-fed-loops.txt` are tracked
  path-keyed registries (S37).
- `tools/check-playbook-parity.sh:226-233` fails a registry kit no carrier names (S39).
- `.governance/policy.json` carries `catalogue_blob` (S41).
- `wc -c` prints 18310 for `skills/session-kickoff/SKILL.md` against 18432
  (`tools/template-size-limits.txt:63`), and 10237 for `.claude/skills/unattended/SKILL.md` against
  10240 (`:154`), PINNED 2026-10-27 (S42, S43).
- `tools/policy/check_policy.py:4291` strips `policy.SETTINGS_VARS` and `CLAUDE_PROJECT_DIR` for its
  own live sessions (S24's model).

Probes re-run at rev-8, at base 35022dc27, for the items pass 1 could not build:

- The fence arm refuses any shape but `build <slug>`
  (`tools/unattended/unattended.sh@c7b88664bc98:20944`), while `derive_lease_ref` already derives
  `unit <slug> <id>` (`tools/unattended/unattended.sh#derive_lease_ref`) (S10).
- `read_build_fence` accepts only `refs/gov/leases/<build>/build`, and `write_return_commit` passes no
  build for a unit branch (`tools/runtime/commit_queue.py#write_return_commit`) (S10).
- `GOV_HARNESS_TABLES` is defined (`tools/runtime/harness.py#resolve_table_path`) and read by
  `resolve_skill_home` (`tools/govkit/upgrade_steps.py#resolve_skill_home`), and govkit's fixture
  sets it (`tools/govkit/selftest.py#check_skill_home`). Finding 21 named an undefined override, so
  it no longer holds, and S15 and AC15 are dropped (§9).
- `git grep -l "# >>> gov_ref_sh" -- tools` names the five carriers S47 lists. Their `write_gov_ref`
  runs the door for four namespaces only (`tools/lib/gov-ref.sh#write_gov_ref`), and only the driver
  sets `GOVREF_DOOR` (`tools/unattended/unattended.sh#resolve_gov_door`) (S47).
- `run_door` admits any ref outside `DOOR_NAMESPACES` unread (`tools/memory-tree/gov_record.py#run_door`),
  and a decision record carries `session` but no node (`tools/unattended/unattended.sh@c7b88664bc98:5585`)
  (S47).
- `wc -c` prints 11495 for `.claude/skills/unattended/SKILL.md`, at its limit row of 11495
  (`tools/template-size-limits.txt@360dc9c0df71:306`), PINNED 2026-12-16 (AC43).
- Pass 1's own commit_keys.py held the old names before S7 (`git show 894f2c84d^:tools/runtime/commit_keys.py`,
  its `SALT_TARGET`, `SALT_ENV` and `SALT_ATTRS`) (S50).
- `git grep -n "runtime returns block parity" -- tools/workflows` prints five lines (S51).

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `write_secret_ref` | Python function, `secret_scan.py` | `write`, OK |
| `tickets.py`: `add_ticket`, `read_queue`, `remove_ticket` | runtime module | `add`, `read`, `remove`, OK |
| `derive_abs_dir` | shell function, `push-main.sh` | `derive`, OK |
| `harness.py --read` | verb | none |
| `cadence.py period` | verb | none |
| `selftest.py --modules` | flag | none |
| `return-unusable` | refusal rule | none |
| `check_fleet_writer` | Python function, `gov_record.py` | `check`, OK |
| `cross-node`, `no-node` | door refusal words | none |
| `GOV_DOOR_SCRIPT`, `GOV_DOOR_NODE` | environment variables, `bindings.sh` | none |
| `runtime/node-salt-to-secret-ref` | upgrade step id | none |
| `read_old_node_salt` | Python function, `node_salt.py` | `read`, OK |
| `node_salt.py --fixture` | flag | none |

### Files touched (estimate)

- `tools/runtime/conformance.py`, `tools/runtime/fixtures/conformance/`, `tools/runtime/harness.py`,
  `tools/runtime/harnesses/claude-code.toml`, `tools/runtime/harnesses/codex.toml`
- `tools/runtime/session_binding.py`, `tools/runtime/session-binding.fragment.json`
- `tools/check-wiring.sh`, `tools/push-main.sh`, `tools/settings-merge.py`
- `tools/runtime/commit_queue.py`, `tools/runtime/commit_keys.py`, `tools/runtime/tickets.py`,
  `tools/runtime/slots.py`, `tools/runtime/session_node.py`, `tools/runtime/secret_scan.py`
- `tools/runtime/returns.py`, `tools/runtime/returns.fragment.json`, `tools/runtime/journal.py`,
  `tools/runtime/selftest.py`, `tools/runtime/launch.py`, `tools/runtime/spike.py`,
  `tools/runtime/cadence.py`, `tools/runtime/intake.py`, `tools/runtime/dispatch.js`,
  `tools/runtime/map-reads.js`, `tools/runtime/supervise.py`, `tools/runtime/inflight.py`,
  `tools/runtime/measure_hook_cap.py` (deleted), `tools/runtime/kit.toml`,
  `tools/runtime/resume-tick.test.sh`
- `tools/memory-tree/record-kinds.toml`, `tools/memory-tree/gov_record.py`,
  `tools/memory-tree/door_fixture.py`
- `tools/lib/resolve-python.test.sh`, `tools/run-gates/selftest-budgets.txt`
- `tools/govkit/subject-pins.tsv`, `tools/govkit/steps/node_salt.py`
- `tools/unattended/unattended.sh`, `tools/lib/gov-ref.sh`, `tools/run-gates/post-merge.sh`,
  `tools/memory-tree/gov-claim.sh`, `tools/runtime/bindings.sh`, `tools/runtime/bindings.py`,
  `tools/runtime/selftest.py`
- `tools/workflows/tier2-review.js`, `tools/workflows/tier2-review.template.js`,
  `tools/workflows/unattended-build.js`, `tools/workflows/unattended-build.template.js`,
  `tools/workflows/unattended-unit.js`
- `tools/codebase-map/map_extractors.py`, `memory/map/features/runtime.md`,
  `memory/map/features/agent-cap.md`, `memory/map/generated/inventories.json`
- `tools/run-gates/run-gates.test.sh`, `tools/run-gates/run-gates.turnstile.test.sh`,
  `tools/process-monitor/selftest.py`
- `tools/unattended/check-unattended.sh`, `tools/unattended/SKILL.template.md`,
  `.claude/skills/unattended/SKILL.md`
- `memory/project/spawn-idiom-sites.txt`, `memory/project/substitution-fed-loops.txt`
- `WIRE-INTO-PROJECT.md`, `.governance/policy.json`, `skills/session-kickoff/SKILL.md`,
  `skills/session-kickoff/manifest-check.sh`, `help/runtime.md`

### Alternatives rejected

- **Two batches split by kit.** The fixes meet in `tools/runtime/kit.toml`,
  `tools/runtime/harness.py` and the claude-code table (S2, S13, S29, S40), so the halves would share
  write paths and M6 forbids running them together.
- **Dropping the returns pack's hold (S8).** The skeptic's other option; it loses the retries
  `roles.retries` exists to give, where a block keeps them.

## 5. Production-readiness checklist

- security — S7 removes a second secret reader; S14 and S25 stop the launch filter stripping an act's
  identity; S44 and S49 close two fail-open paths; S47 puts every `refs/gov/` write behind the scan.
- perf / scale — S13 runs every runtime module fixture in one leg; its budget row bounds it.
- error / empty / loading states — S13 and S29 refuse an empty population.
- observability — S3's session line and S48's journal line name their cause.
- risks — until this unit builds, the criteria these findings name cannot pass as written: unit 8
  AC4, unit 13 AC4, unit 14 AC1 and AC4, unit 40 AC3, unit 41 AC3 and unit 42 AC1. Their builders
  record each as answered by this unit's criterion of the same finding. S47 refuses a `refs/gov/`
  write from a carrier with no door wired, `door — not wired`, so it wires every carrier that writes
  one; S10 refuses a unit push whose lease another session took over.
- testing — the criteria in §6 and the arms in §7.
- migration — S7's salt moves its environment name to `GOV_SECRET_NODE_SALT`; a node that injected
  `GOV_NODE_SALT` sets the new name, as S50's up tells it. S50 carries a keychain salt to its new name
  additively, its down writing nothing because the old entry stays. S47's decision record gains a key
  additively. S28 changes no ticket file's shape.
- user docs — S39's runbook section; S42's `help/runtime.md` paragraphs.

## 6. Acceptance criteria

- **AC1** — When `python conformance.py run --replay claude-code-2.1.292`
  runs, its rows include `prompt-submit`. Red when: the row stays `unmeasured` after a replay.
- **AC2** — When `python harness.py --check` runs over both tables, it exits 0 with
  `reattach-cap-bytes` and `session-start-output-cap` present. Red when: either name is refused.
- **AC3** — When the planted claude-code table reads `on-failure = "no"`, `check-wiring.sh --session`
  prints `onFailure ignored by`. Red when: the session line reads the row nowhere.
- **AC4** — When `python commit_queue.py --fixture --plant pending-act` enqueues a commit for an act
  whose record reads `session: pending`, it prints `session pending` and commits nothing.
  Red when: a commit with a pending session is enqueued.
- **AC5** — When an act commit is enqueued in `commit_keys.py`'s fixture, its trailers carry
  `Gov-Act`, `Gov-Item`, `Gov-Unit` and `Gov-Session: <sid>`. Red when: only `Gov-Act` is written.
- **AC6** — When `git grep -n "harness-session\|mint_act" -- tools/runtime` runs, it prints nothing,
  and `session_node.py`'s fixture prints a non-empty `runs-in` edge. Red when: the join is empty.
- **AC7** — When `git grep -n "CredReadW\|secret-tool" -- tools/runtime` runs, it names only
  `secret_scan.py`, and `GOV_SECRET_NODE_SALT=ab python commit_keys.py salt` prints a salt-derived
  digest. Red when: a second reader remains.
- **AC8** — When `node dispatch.js SubagentStop` runs the returns pack on an oversized return, stdout
  carries `{"decision":"block"` and `rule — return-unusable`. Red when: the stop is not held.
- **AC10** — When `unattended.sh --lease fence unit <slug> <id>` runs in a scratch clone whose session
  holds that unit lease, it prints one line `fence — refs/gov/leases/<slug>/unit/<id> <tip> <beat>`,
  exit 0; after another node takes the lease over, the holder's `run_build_push` of
  `gov/<slug>/<id>` prints `build push — not pushed: lease refused` and the remote branch is unchanged.
  Red when: the verb refuses the unit form, or the unit push lands after the take-over.
  fixture: the two-clone scratch remote the runtime selftest's queue-fence case builds; the tree
  holds none.
  **Mark:** Moved to TOOL-dWellOiledMachine-992.
- **AC12** — When `python -c "import journal; print(journal.JOURNAL_CLASSES)"` runs in
  `tools/runtime`, none of the four dropped classes is printed. Red when: one remains.
- **AC13** — When each runtime module runs its own `--fixture` flag, each exits 0 with a non-zero
  count, and `grep -c "runtime selftest"` over the run-gates budget file `selftest-budgets.txt`
  prints 1. Red when: a module fixture runs under no leg, or the population is empty.
- **AC14** — When `launch_act` builds an act launch, its environment carries `GOV_ACT`,
  `GOV_SESSION_KIND` and `GIT_COMMITTER_EMAIL=<act>@gov-act.invalid`. Red when: the filter strips
  them.
- **AC16** — When the commit queue's fixture pushes from `na` holding `push-main-active` with a 60 s
  stub bar, the push finishes within 10 s printing `decision skip-nondefault`. Red when: it waits
  for the bar.
- **AC17** — When the session-start hook's `next` verb is stubbed to hang, the last line reads
  `next — none · unanswered · next verb did not answer in 10s`. Red when: the `<answer>` segment is
  missing.
- **AC18** — When `grep -n 'tag = "record.act"' record-kinds.toml` runs, it prints
  the row. Red when: the row reads `record-kind.act`.
- **AC20** — When `python cadence.py period weekly --at 2026-10-27T00:00:00Z` runs, it prints the
  period key. Red when: the verb is unknown.
- **AC22** — When `tools/push-main.sh`'s fixture stores the trusted path as `C:\…`, the landing is
  not refused; with a drifted path it is. Red when: one directory's two spellings compare unequal.
- **AC23** — When `intake.py fixture --case multiline` submits `a\nb\n`, the stored `.md` holds no
  `\r\n` and equals the typed bytes. Red when: a CR is added.
- **AC24** — When `python spike.py --fixture --case env` launches a stub that dumps its environment,
  no `CLAUDE_CODE_` or `MESSAGING_` key reaches it, and `case.toml` lists the child's keys.
  Red when: a parent session key leaks.
- **AC25** — When `launch_act` runs under an environment holding `SYSTEMROOT` and `SYSTEMDRIVE`,
  both survive the filter. Red when: `SYSTEMDRIVE` is dropped.
- **AC28** — When `git grep -n "def add_ticket" -- tools/runtime` runs, it prints only `tickets.py`,
  and the commit queue's and the slots' fixtures pass their ordering cases. Red when: a second FIFO
  remains.
- **AC29** — When one byte of `unattended-unit.js`'s `gov_returns_js` block changes in a scratch
  copy, the parity row `gov_returns_js` names that file; `grep -c "check-block"
  tools/runtime/returns.py` prints 0. Red when: a drifted copy passes.
- **AC30** — When `conformance.py run --replay` runs over the recorded transcript, it writes
  `session-start-output-cap`, and `git ls-files measure_hook_cap.py` prints nothing.
  Red when: a second measurer remains.
- **AC31** — When a stub `python` exiting 9009 is first on `PATH`, `node dispatch.js` writing a
  `hook-failure` line still writes it, and `git grep -n "'python'" -- tools/runtime` prints nothing.
  Red when: a pack spawns a bare `python`.
- **AC34** — When the codebase map is re-rendered, `grep -c "PreToolUse tools/hooks/agent-cap.js"
  memory/map/generated/inventories.json` prints 1 or more. Red when: only dispatcher keys remain.
- **AC35** — When `git grep -n "\.git/health\.log" -- tools/run-gates tools/runtime tools/process-monitor`
  runs, it prints nothing. Red when: a suite still reads the retired path.
- **AC36** — When `grep -n "resume-tick.sh" tools/unattended/check-unattended.sh` runs, neither
  `:4862`'s exemption nor `:5779`'s scan remains. Red when: check 36 still carries a STALE row.
- **AC37** — When `grep -c "tools/unattended/resume-tick.test.sh\|tools/unattended/gate-guard" memory/project/spawn-idiom-sites.txt`
  runs, it prints 0. Red when: an old-path row remains.
- **AC39** — When `bash tools/check-playbook-parity.sh` runs, it does not fail 4 for `runtime`.
  Red when: the runbook never names the kit.
- **AC40** — When `python tools/run-gates/leg_factory.py --conform` runs, it exits 0, and each runtime
  leg's `[[gate_leg]]` row in the runtime kit's `kit.toml` carries a non-empty `enforces`.
  Red when: a runtime leg has no declaration, or one carries no `enforces`.
  **Mark:** Moved to TOOL-dWellOiledMachine-992.
- **AC41** — When `python tools/policy/policy.py mirror --write` runs, `git diff --stat
  .governance/policy.json` prints nothing afterwards. Red when: the mirror differs from its render.
- **AC42** — When `wc -c skills/session-kickoff/SKILL.md` runs, it prints 18432 or less. Red when:
  the paragraphs push it over.
- **AC43** — When `wc -c .claude/skills/unattended/SKILL.md` runs, it prints at most the figure of
  that file's row in `tools/template-size-limits.txt`, the row the `unattended skill size` leg reads
  through `check-template-size.sh`. Red when: the `next.py` read pushes it past that row.
  figure: DERIVED from the row at observation; at rev-8 the row and the render both read 11495
  (`tools/template-size-limits.txt@360dc9c0df71:306`), PINNED 2026-12-16. Check 25 requires the
  playbook literal `there is no machine half`, so the earlier 10240 cannot be met.
- **AC44** — When `intake.py fixture --case no-prompt-field` and `--case bad-json` run, each hook exits
  1. Red when: either exits 0.
- **AC45** — When two packs of 300000 and 400000 `budget-ms` share an entry, the rendered `timeout`
  is 710. Red when: it is 410, the largest alone.
- **AC46** — When the dispatcher fixture sends a `UserPromptSubmit` refusal and a `PostToolUse`
  context, the first is emitted unchanged and the second's context joined. Red when: either
  event has no row.
- **AC47** — When `python door_fixture.py --case life-token` writes a `refs/gov/life` request
  carrying a token, the write is refused by the scan; `--case binding-node` refuses a
  `refs/gov/bindings/` write whose `node` is not the `--node` tag `cross-node` and admits the
  supervisor's own with no session set; and
  `git grep -c "refs/gov/bar-red) ;;" -- tools/lib/gov-ref.sh tools/unattended/unattended.sh tools/run-gates/post-merge.sh tools/memory-tree/gov-claim.sh tools/runtime/bindings.sh`
  prints 1 for each file. Red when: a write under `refs/gov/` outside the exempt row is pushed
  unscanned.
  **Mark:** Moved to TOOL-dWellOiledMachine-992.
- **AC48** — When `python supervise.py --fixture --plant binding-unreachable` makes the remote
  unreachable, nothing launches and the journal names `binding=failed`. Red when: the act launches.
- **AC49** — When `python inflight.py --fixture --plant unmeasured-hold` runs, the call is denied at
  once with `admission — waiting`. Red when: the pack crashes and admits the call.
- **AC50** — When S50's step program runs with `--fixture` over a scratch target whose
  store holds a value under `gov-node-salt` and none under `node_salt`, the up leaves
  `read_secret_ref("node_salt")` returning that value byte-equal and the old entry in place, the
  witness exits 0, and a second up writes nothing; it prints `node-salt: PASS`.
  Red when: the up mints a new salt, or the value read back differs from the old one.
  fixture: an in-memory stand-in for `secret_scan`'s store reads and writes, so the real Credential
  Manager and libsecret are never touched; the tree holds none.
  **Mark:** Moved to TOOL-dWellOiledMachine-992.
- **AC51** — When `git grep -n "runtime returns block parity" -- tools/workflows` runs, it prints
  nothing, and `git grep -l "PARITY_ROWS" -- tools/workflows` lists the five files S51 names.
  Red when: a comment still names the leg.
  **Mark:** Moved to TOOL-dWellOiledMachine-992.

## 7. Gates

`check-wiring self-test` · `codebase-map adopter e2e` · `codebase-map gate coverage` · `codebase-map kit selftest` · `codebase-map coverage + freshness` · `govkit acceptance matrix` · `govkit refusal join` · `govkit selftest` · `govkit selfcheck` · `lexicon naming predicates` · `manifest-check self-test` · `measure-legs selftest` · `policy fixtures` · `process-monitor census selftest` · `recall floor` · `recall floor arms` · `run-gates canary` · `run-gates gov canary` · `run-gates turnstile` · `scratch-guard self-test` · `straggler-guard arms` · `transition-audit arms` · `playbook parity` · `kickoff engine size <=18KiB` · `unattended skill size` · `unattended kit gate` · `python resolver (behaviour + inline parity + idiom ban)` · `shell hygiene (a loop fed by a command substitution)` · `shell hygiene (a fork spent on builtin work)` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `runtime selftest` · `commit-keys selftest` · `runtime points registry` · `runtime session-binding fixtures` · `runtime workspace fixtures` · `runtime bindings fixtures` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `spawn-guard self-test` · `verifier fan-out self-test` · `tier2-review self-test` · `unattended-build self-test` · `review-join self-test`

The unattended kit's self-test suites are waived for this build's landing (README rule 8).

S47's five `gov_ref_sh` copies are held byte-identical by the `gov_ref_sh` row of `PARITY_ROWS` in
`tools/lib/resolve-python.test.sh`, which the `python resolver (behaviour + inline parity + idiom ban)`
leg runs; the leg line above names it.

New arm: tools/runtime/selftest.py · covers AC2 AC10 AC13 AC24 · the module population staged empty, a planted unknown capability name, a stub child receiving the parent's keys, and a unit push after its unit lease is taken over · none
New arm: tools/lib/resolve-python.test.sh · covers AC29 · one byte changed in a scratch copy of a `gov_returns_js` block · none
New arm: tools/runtime/dispatch.test.sh · covers AC8 AC46 · the returns pack exiting 2 and the two new events, staged against a dispatcher with no row for them · none

## 8. Open questions

- **F1 — How does `bindings.sh` reach the record door and this node's fleet tag (S47)?** The
  runtime kit imports no sibling kit, and only the driver resolves the door today.
  (a) Its caller passes both: `write_binding_sh` sets `GOV_DOOR_SCRIPT` from
  `launch.resolve_kit_dir`, a module the supervisor imports, and `GOV_DOOR_NODE` from
  `profile.resolve_repo_fleet_tag`, a module of its own kit, and `bindings.sh` builds the array
  from them. Any later Python caller
  wires it the same way.
  (b) `bindings.sh` carries an inline resolver block and a fleet-tag read of its own: a new parity row
  and a second bash fleet-tag reader.
  (c) Exempt `refs/gov/bindings/` from the door: no fleet-tag rule, against the finding's fix.
  Recommendation: (a).
  RESOLVED (agent, 2026-12-16, delegated): (a), under the run's M3 mandate.
  options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, the spec audit round 1's 49 medium and low findings batched.
- rev-2 · 2026-10-27 · §3 · Edges: the reciprocal of each edge the spec audit of the round-1
  promotions' promoted units declare on this unit, mirrored from TOOL-dWellOiledMachine-84, TOOL-dWellOiledMachine-85, TOOL-dWellOiledMachine-90.
- rev-3 · 2026-10-27 · §3 · Edges: the reciprocal of each edge the spec audit of the round-2
  promotions' promoted units declare on this unit, mirrored from TOOL-dWellOiledMachine-94.
- rev-4 · 2026-10-28 · §1, §2 S13, S29, S40, §3 Edges, §4 Files touched and Alternatives, §6 AC40 ·
  each runtime leg edited in its `[[gate_leg]]` declaration with `enforces` and rendered by
  `leg_factory.py --write`, per the parents' cross-check
  `2026-10-28-build-TOOL-dWellOiledMachine-1-parents-crosscheck`, row 163.
- rev-5 · 2026-12-03 · §6 AC40 · the untracked path `tools/runtime/kit.toml` re-worded to the runtime
  kit's `kit.toml`, by the brief 2026-12-03-prompt-TOOL-dWellOiledMachine-45-reground-brief and the
  record 2026-12-03-build-TOOL-dWellOiledMachine-1-asbuilt-crosscheck, rows none.
- rev-6 · 2026-12-05 · §7 · names the runtime selftest leg its files touched trip, by the brief 2026-12-05-prompt-TOOL-dWellOiledMachine-16-runtime-leg-brief.
- rev-7 · 2026-12-14 · §7 · names the commit-keys selftest leg that §4's `tools/runtime/session_binding.py` trips; the runtime points registry leg that §4's `tools/runtime/conformance.py` trips; the runtime session-binding fixtures leg that §4's `tools/runtime/harness.py` trips; the runtime workspace fixtures leg that §4's `tools/runtime/commit_queue.py` trips, by the brief 2026-12-14-prompt-TOOL-dWellOiledMachine-4-legs-brief.
- rev-8 · 2026-12-16 · §1, §2 S9 S10 S11 S12 S15 S16 S17 S19 S21 S26 S27 S28 S32 S33 S38 S40 S43
  S46 S47 S50 S51, §3, §4, §5, §6 AC9 AC10 AC11 AC15 AC19 AC21 AC26 AC27 AC32 AC33 AC38 AC43 AC47
  AC50 AC51, §7, §8 F1 · the second pass's re-spec, by the brief
  2026-12-16-prompt-TOOL-dWellOiledMachine-79-rev8-brief, its base moved to 35022dc27. Each item is
  marked with what pass 1 (894f2c84d, 35022dc27) built, per its acceptance ledger
  2026-12-16-build-TOOL-dWellOiledMachine-79-acceptance-ledger. S10 specs the `unit` fence in the
  driver and the queue. S15 and AC15 are dropped: `GOV_HARNESS_TABLES` is defined in
  `tools/runtime/harness.py` and govkit reads the runtime kit from its own install, so finding 21's
  undefined override no longer exists. S47 names its five `gov_ref_sh` copies, the parity row that
  holds them, and each carrier's door wiring (F1). AC43 reads the gated limit row. S50 adds the node
  salt's upgrade step, and S51 the stale parity comments. The rev bumps of CLOSED specs are dropped,
  a CLOSED spec being frozen (P19), and each correction is recorded in its item. The dropped
  sentences: "Spec N takes a rev bump" of S9 (8), S11 (42), S19 (1), S21 (17), S26 (10), S27 (15),
  S32 (57, 4, 13, 29, 16, 17), S33 (14) and S38 (28); "spec 16 takes a rev bump dropping them from
  S3 and §3" and spec 47's re-worded edge, of S12; "spec 14 takes a rev bump dropping
  GOV_HARNESS_TABLES from AC4", of S15; "spec 40 takes a rev bump so stated", of S16; "spec 23 takes
  a rev bump so stated", of S17; "Specs 9 and 11 take rev bumps correcting F1 and F3", of S28; and
  "Spec 10 takes a rev bump adding them", of S46. The criteria that read only those bumps, AC9,
  AC11, AC19, AC21, AC26, AC27, AC32, AC33 and AC38, are dropped with them.
- rev-9 · 2026-12-16 · status CLOSED · §2 S10 S40 S47 S50 S51 · §6 AC10 AC40 AC47 AC50 AC51 · the close,
  by the brief 2026-12-16-prompt-TOOL-dWellOiledMachine-79-rev9-brief, its base moved to 33b221189.
  The fix pass 33b221189 ended CONVERGED at reds 0, so the driver's check 37 refuses a second pass;
  the five items rev-8 left for it, and their criteria, are marked Moved to TOOL-dWellOiledMachine-992
  with their text in place (P19), and the spec closes over what passes 894f2c84d, 35022dc27 and
  33b221189 built.

## 10. Reuse audit

Each item extends the seam its finding names: `derive_conformance_rows` (S1, S30), `read_secret_ref`
(S7), `PARITY_ROWS` (S29), `pyrun.sh` (S31), `journal.py read` (S35), `resolve_kit_dir` and the
playbook's carriers (S39), and the door (S47). The probe
`python tools/codebase-map/reuse_lookup.py "batch the spec audit minor findings"` ranked `audit`,
`read_spec_revisions` and `parse_spec_h1`, spec readers rather than any fix's seam, so the seams are
the per-item ones above; S28's ticket queue is the one new module, extracted at its second instance.

Rev-8's items extend: `write_fence_beat`, `derive_lease_ref` and `read_build_fence` (S10); the
`gov_ref_sh` block, `run_door` and the driver's `resolve_gov_door` (S47); the `[[upgrade]]` row
and step program shape of `tools/govkit/steps/gov_session.py`, and `secret_scan.py`'s
`read_credential_manager` and `write_secret_ref` (S50). The probes
`python tools/codebase-map/reuse_lookup.py "carry a secret from an old credential store name to a new one at upgrade"`
and `"fence a push on a unit lease"` ranked `scan_secrets`, `derive_env_name` and name helpers, and
nothing for the fence, so no seam beyond those fits.

Recall terms used: `python tools/memory-recall/query.py "how are a spec audit's medium and low
findings batched" --terms "minors batch spec audit medium low promoted findings write set capability
rows pyrun"`
