# TOOL-dWellOiledMachine-115 — the round-5 promotions audit's 24 medium and low findings, batched: loader counts, pathspecs, the bare-bash walk, the predicate's cache and attribution, fixture directories and citations

**Status:** CLOSED · rev-6 · 2026-12-18 · node a · Tier-2 · base 0689e7fa · streams tooling · order 72 · advances TOOL-dWellOiledMachine-62

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 |
| [2026-10-27-build-TOOL-dWellOiledMachine-115-deviation-1151.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-115-deviation-1151.md) | deviation | — |
| [2026-12-06-build-TOOL-dWellOiledMachine-115-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-115-acceptance-ledger.md) | journal | — |
| [2026-12-18-build-TOOL-dWellOiledMachine-115-widen-76.md](../build/2026-12-18-build-TOOL-dWellOiledMachine-115-widen-76.md) | widen | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-115-deviation-1556.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-115-deviation-1556.md) | deviation | — |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-126 |
| [2026-12-17-prompt-TOOL-dWellOiledMachine-115-1-prompt-writer.md](../prompts/2026-12-17-prompt-TOOL-dWellOiledMachine-115-1-prompt-writer.md) | log | — |
| [2026-12-17-prompt-TOOL-dWellOiledMachine-115-2-spec-writer.md](../prompts/2026-12-17-prompt-TOOL-dWellOiledMachine-115-2-spec-writer.md) | log | — |
| [2026-12-17-prompt-TOOL-dWellOiledMachine-115-spec-pass-brief.md](../prompts/2026-12-17-prompt-TOOL-dWellOiledMachine-115-spec-pass-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dWellOiledMachine-109-spec-audit.md](../reviews/2026-10-27-review-TOOL-dWellOiledMachine-109-spec-audit.md) | spec-audit | TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 |
| [2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md) | diff-review | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 TOOL-dWellOiledMachine-975 TOOL-dWellOiledMachine-976 TOOL-dWellOiledMachine-977 TOOL-dWellOiledMachine-978 TOOL-dWellOiledMachine-979 TOOL-dWellOiledMachine-980 TOOL-dWellOiledMachine-981 TOOL-dWellOiledMachine-982 TOOL-dWellOiledMachine-984 TOOL-dWellOiledMachine-990 TOOL-dWellOiledMachine-991 TOOL-dWellOiledMachine-992 TOOL-dWellOiledMachine-993 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of the round-5 promotions
(`memory/builds/dWellOiledMachine/reviews/2026-10-27-review-TOOL-dWellOiledMachine-98-spec-audit.md`)
exited BOUNDED with 24 confirmed findings below HIGH. BUILD-METHOD M4 promotes every one of them,
batched into ONE unit, and this is that unit. It closes, by report id:

- MEDIUM (14): 1, 2, 3, 8, 9, 10, 11, 12, 14, 16, 23, 26, 30, 31.
- LOW (10): 6, 7, 13, 15, 17, 18, 19, 24, 25, 32.

Several findings share a report item (M1: 1, 8, 26; M2: 2, 9; M3: 3, 11, 23; M5: 12, 16, 30; L1: 6,
15, 24), and each keeps its own scope item here. Findings 13 and 32 are taken at their skeptics' low
grade, and findings 8, 9, 10, 23 and 26 at their skeptics' medium grade; those grades bind. Each finding
takes the fix its skeptic judged SOUND, or the skeptic's corrected fix where the report marks the
finder's UNSOUND (finding 30).

Three medium items describe a defect a promoted unit already closes: M1 and M2 are the loader
counts that TOOL-dWellOiledMachine-113 and -114 scope, and M4 is the AC12 that
TOOL-dWellOiledMachine-109 rewrites. Here each of those findings takes the part of its fix those
units do not: the edge, the recorded measurement, or the guard against stripping a correct line.

The findings land on specs 98 to 108, so this unit repairs none in particular and sits after every
unit of the build. One unit, not two: findings 15 and 24 each amend specs on both sides of any split
by spec, finding 26 reads specs 96 and 97 together, and every amendment moves this build's README
rev cells, a generated render two halves would both write (M6 clause 3).

## 2. Scope (IN)

Each item names its finding, its report item and the spec it amends. "Spec N takes a rev bump" means
spec N is amended by S25's route, its §9 line naming this unit and the finding. Where the amended
text is itself an amendment of a further spec, that further spec receives the corrected text when
spec N's own amendment lands at the same M2 cross-read.

- **S1** — Finding 1 (M1), on TOOL-dWellOiledMachine-103 §3 and TOOL-dWellOiledMachine-104 §3.
  Spec 103's Edges gains "**consumes-from** `TOOL-dWellOiledMachine-104` — 96 §4's fixture, whose
  first line carries the loader string 103 AC1 counts, so AC1 reads 96's §6 preamble alone", and
  spec 104's Edges gains "**hands-off** `TOOL-dWellOiledMachine-103` — the fixture line that shares
  the loader string 103 AC1 counts in spec 96", in the same spec pass, so the edge keeps both ends.
  Observed by AC1.
- **S2** — Finding 8 (M1), on 103 §4 Evidence. It gains the line "After 103 S2 and 104 S1 land,
  spec 96 carries the loader string twice, once in its §6 preamble and once on the first line of §4's
  fixture: on a scratch copy built 2026-10-27, 2 over the whole file and 1 in the preamble." Observed
  by AC2.
- **S3** — Finding 26 (M1), on 103 AC1 and 106 AC1. Nothing is amended for the count itself, which
  units 113 and 114 scope to the preamble. This item takes the consequence finding 26 names, a
  builder stripping a fixture's loader line to make a whole-file count read 1: at this unit's pass
  each fixture still carries its loader line. Observed by AC3.
- **S4** — Finding 2 (M2), on TOOL-dWellOiledMachine-106 §3 and TOOL-dWellOiledMachine-107 §3.
  Spec 106's Edges gains "**consumes-from** `TOOL-dWellOiledMachine-107` — 97 §4's fixture, whose
  first line carries the loader string 106 AC1 counts, so AC1 reads 97's §6 preamble alone", and spec
  107's Edges gains "**hands-off** `TOOL-dWellOiledMachine-106` — the fixture line that shares the
  loader string 106 AC1 counts in spec 97", in the same spec pass. Observed by AC1.
- **S5** — Finding 9 (M2), on 106 §4 Evidence. It gains the line "After 106 S2 and 107 S1 land,
  spec 97 carries the loader string twice, once in its §6 preamble and once on the first line of §4's
  fixture: on a scratch copy built 2026-10-27, 2 over the whole file and 1 in the preamble." Observed
  by AC2.
- **S6** — Finding 3 (M3), with finding 17 of the round-6 promotions audit (H2) and findings 4, 5
  and 14 of the round-7 promotions audit, on TOOL-dWellOiledMachine-108 AC8, S8, S9 and S10. Spec
  108's AC8 runs
  `git ls-files --error-unmatch 'tools/runtime/supervise.py' 'tools/memory-tree/door_fixture.py'` in
  place of the bare names, and 108 S8 spells the same quoted pathspec, so 97 AC1 and, through 108 S9,
  94 AC8 and 90 AC20 receive it quoted as their liveness half; 108 S10 has 90 AC20 run its walk over
  `'tools/runtime/supervise.py' 'tools/memory-tree/door_fixture.py'`, and has 97 S1's clause for 94
  AC8 run 90 AC20's walk over the same quoted pair, in place of its `git grep` line and that line's
  unquoted pathspec. Each path sits inside single quotes, so the `spec tokens` paths join skips it
  before units 90 and 94 build the files. The rev bump of spec 108 that applies this item adds S8 and
  S9 to 108's hands-off line to TOOL-dWellOiledMachine-115. Observed by AC4's clause on 108 S8 and
  S10.
- **S7** — Finding 11 (M3), on 108 §4 Evidence. It gains the line "From the repository root,
  `git ls-files --error-unmatch lib-unattended.sh` exits 1 and
  `git ls-files --error-unmatch tools/unattended/lib-unattended.sh` exits 0, measured 2026-10-27: a
  bare pathspec matches only a file at the root (S8)." Observed by AC4.
- **S8** — Finding 23 (M3), on 108 AC8's red case, which reads "Red when: either file is absent and
  the bare-bash check passes over nothing, or a pathspec names a bare filename, which matches only a
  file at the repository root." Observed by AC4.
- **S9** — Finding 10 (M4), on 108 §4 Evidence. Its line on the AC20 slice reads "The flattened AC20
  slice of spec 90, as committed at 05ab0d1f8, prints 0 for each full path and 1 for each bare name,
  so AC12's full-path counts read red before 97 S1's rewrite and bare-name counts could not (S12,
  S13)." Observed by AC5.
- **S10** — Finding 12 (M5), on 108 S10 and §4. 108 S10's walk becomes §4's walk below, which flags
  every List or Tuple literal whose first element is the constant `'bash'` wherever it sits: a direct
  argv, a variable or walrus target, an `args=` keyword, or the left operand of `+`. 108 §4's
  Evidence line on the walk is replaced by the first line of this spec's §4 Evidence, and 108 §4
  gains the sub-head `### What the walk does not check` with the three bullets below. Observed by AC6.
- **S11** — Finding 16 (M5), with findings 2, 13, 15 and 22 of the round-6 promotions audit, on 108
  S10 and §10. The walk exempts nothing, a `resolve_shell_argv` argument included, for the reason §4
  gives. It prints one last line, `subprocess calls <k>`, a liveness count modelled on
  `test_no_bare_bash_argv` (`tools/run-gates/measure_legs.py:2682`). 108 S10 has every consumer of
  the walk expect exactly that one line with `k` of 1 or more: 90 AC20; 94 AC8, whose 'expecting no
  output' in 97 S1 reads 'expecting exactly the line `subprocess calls <k>`'; and 97 AC1, whose 'it
  prints nothing' reads 'it prints exactly the line `subprocess calls <k>`' and whose files, 'the
  supervisor and the door fixture, `supervise.py` and `door_fixture.py`', read
  `'tools/runtime/supervise.py' 'tools/memory-tree/door_fixture.py'`. S10 and 108 §10 cite
  `test_no_bare_bash_argv` as the guard the walk is modelled on and leaves unchanged: that guard scans
  only its own `__file__`, reads only calls with `n.args` and asserts `calls >= 3`, while the walk
  reads every `bash`-led literal in the two files and expects `k` of 1 or more. Observed by AC6.
- **S12** — Finding 30 (M5, the skeptic's corrected fix), on 108 S10 and AC10. 94 AC8's red arm
  stages six cases in a scratch copy of `supervise.py`: the three 108 S10 names, then
  `cmd = ['bash', 'x']; subprocess.run(cmd)`, `subprocess.run(args=['bash', 'x'])` and
  `subprocess.run(['bash', 'x'] + y)`. 108 AC10 becomes §4's AC10 text, whose spelling counts
  `isinstance(n,(ast.List,ast.Tuple))` and requires `not in ok` absent, which only this walk
  satisfies. Observed by AC7.
- **S13** — Finding 14 (M6), on TOOL-dWellOiledMachine-98 §4 and §5. 98's predicate fills `_SUBJ`
  from one `read_attribution_tokens` pass over the window before `build_commit` walks it; spec 98's
  §4 holds the function, its one text. 98 §5's perf line reads "one attribution pass, one `git log` and one
  `build_commit` walk per call; uncached, `build_commit` took 5 m 04 s over a 1081-commit window and
  1.2 s with `_SUBJ` filled, measured 2026-10-27." Observed by AC8.
- **S14** — Finding 31 (M7), on TOOL-dWellOiledMachine-101, -104 and -107 §4, §5 and the criteria
  texts their S2 and AC2 spell. In each fixture,
  `fx=$(cygpath -u "$TEMP")/abb9N; rm -rf "$fx"; git init -q "$fx"; cd "$fx" || exit 1` becomes
  `fx=$(mktemp -d "$(cygpath -u "$TEMP")/abb9N.XXXXXX"); trap 'cd /; rm -rf "$fx"' EXIT; git init -q "$fx"; cd "$fx" || exit 1`
  and the last line becomes `cd - >/dev/null; rm -rf "$fx"; trap - EXIT`, N being 5, 6 or 7. Each
  `fixture:` text reads "a git repository in a fresh `abb9N.XXXXXX` under `%TEMP%` directory, removed when
  the script exits", and each §5 risks line adds "each run makes its own directory, so two runs on one
  machine never share a repository". Observed by AC9.
  **Readers:** by name: `memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-101.md`, `memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-104.md` and `memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-107.md`, whose fixtures carry the replaced lines. by value: NO VALUE READERS — the fixture directory is read only by its own script.
- **S15** — Finding 6 (L1), on TOOL-dWellOiledMachine-99, -102 and -105 §4 Evidence. Each line
  citation of spec 95, 96 or 97 is rewritten by bullet label, as §4's table lists. Observed by AC10.
- **S16** — Finding 15 (L1), on 98 §4 Evidence and 108 §4 Evidence, by §4's table. Observed by AC10.
- **S17** — Finding 24 (L1), on TOOL-dWellOiledMachine-100, -103 and -106 §4 Evidence, by §4's
  table. Observed by AC10.
- **S18** — Finding 7 (L2), on 108 S21 and AC19. 108 S21 reads "Finding 26 (L8), on 97 S20 and AC14.
  Spec 97's S20 has the pass grep `## Dispositions` for `SEV · TOOL-dPlacedRequest-<id> ·` before
  appending, and append only when it is absent; its AC14 reads 'prints exactly 1' in place of 'prints
  1', and no count is added to its AC12. Observed by AC19." 108 AC19 gains "`<AC14 of spec 97>` piped
  to `grep -c "exactly 1"` prints 1, and `<AC12 of spec 97>` piped to `grep -c "SEV · "` prints 0".
  Observed by AC11.
- **S19** — Finding 13 (L3), with finding 3 of the round-6 promotions audit (M3), on 108 AC15 and
  S17. 108 S17's pointer is spelled: spec 95's S1 text for 90's S1 ends with the sentence 'Its
  build-order rows are refreshed by TOOL-dWellOiledMachine-93's tree-wide re-render.' 108 AC15's
  first clause reads 'When `<S1 of spec 90>` is piped to `grep -c "tree-wide re-render"`, it prints
  1', a phrase only 108 S17 adds: 95 S1's text for 90's S1 carries none. Observed by AC12.
- **S20** — Finding 17 (L4), on 98 §4. A subject-only read of A misses an amendment whose `Pass:`
  trailer names its unit. Wave 3a made A the first commit whose attribution tokens hold the amending
  unit's id; wave 5a replaced that read, since every amendment commit carries `Pass: none`, which
  names no unit, with the amended spec's §9 content, which no trailer blanks (98 S4, 98 §8 F2). 98's
  bullet **A** says so, and names `tools/unattended/lib-unattended.sh:1149`, the superseded reader.
  Observed by AC8.
  **Readers:** by name: `memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-98.md`, whose bullet **A** names the superseded attribution read, and this spec's AC8, which counts it gone. by value: NO VALUE READERS — spec prose no program reads.
- **S21** — Finding 18 (L5), on 101, 104 and 107 §10. Each names `build_fixture`
  (`tools/memory-tree/routed_commits.py:387`), which builds a scratch repository from an ordered
  commit list in one `git fast-import`, and says why it is not used: it is Python inside a kit
  self-test, and the fixture must run the bash predicate between commits on several branches.
  Observed by AC13.
- **S22** — Finding 19 (L6), on 107 §4's fixture. Before its `cd`, the fixture reads 97 AC15's loop,
  `l=$(awk '/^- \*\*AC15\*\*/{p=1} /^- \*\*AC16\*\*/{p=0} /^## 7\./{p=0} p' memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-97.md | tr -s '\n ' ' ' | grep -o 'for n in [^`]*done')`,
  exits 1 when it is empty, and its `loop()` becomes
  `loop() { r=$(eval "$l" | tr '\n' ' '); echo "[${r% }]"; }`. 107 §10 then says the fixture runs
  AC15's own loop. Observed by AC14.
- **S23** — Finding 25 (L7), on 108 §4 Files touched and S11. Files touched gains
  `memory/builds/dWellOiledMachine/RUN.md`, and 108 S11's last sentence reads "The two spec
  templates are not edited (§8 F1); the M2 cross-read that lands S11 appends to
  `memory/builds/dWellOiledMachine/RUN.md` the surfaced park entry F1 names." Observed by AC15.
- **S24** — Finding 32 (L8), on 108 AC11, the S11 half. AC11 gains
  "`awk '/^## 7\./{p=1;next} /^## 8\./{p=0} p' <spec 93> | grep -c "kit/dogfood doc parity"` prints
  1, and `awk '/^### Files touched/{p=1;next} /^#/{p=0} p' <spec 93> | grep -c "tools/memory-tree/README.md"`
  prints 1". The S13 half is TOOL-dWellOiledMachine-110's AC22. Observed by AC16.
- **S25** — The route. Every rev bump above is made by the build run's main loop at BUILD-METHOD M2's
  cross-read, before its first code pass, in a spec pass whose commit touches specs 98 to 108 and
  whose subject names this unit and none of TOOL-dWellOiledMachine-90 to -94. It lands before the
  amendments those eleven specs make are applied. At this unit's own pass, at order 72, nothing is
  written: the pass runs AC1 to AC17 and records them. Observed by AC17.

## 3. Non-goals (OUT)

- The blocker and the high items: B1, TOOL-dWellOiledMachine-109; H1, -110; H2, -111 and -112; H3,
  -113; H4, -114.
- The report's left-shift gates: each finding here is closed by its own criterion, and a lint over
  specs is a separate mechanism (M2).
- No code written at this unit's pass: the code the amended specs describe is built by their units.
- No kit function for the predicate: TOOL-dWellOiledMachine-98 §8 F1 keeps it in spec 98's §4.

### Edges

- **consumes-from** `TOOL-dWellOiledMachine-98` — the predicate in §4 and §5's perf line, rewritten in spec 98's §4, its one home, which AC17 called until §8 F1 settled it (S13, S16, S20)
- **consumes-from** `TOOL-dWellOiledMachine-99` — §4 Evidence's citations (S15)
- **consumes-from** `TOOL-dWellOiledMachine-100` — §4 Evidence's citations (S17)
- **consumes-from** `TOOL-dWellOiledMachine-101` — §4's fixture, §5, §10 and the S2 and AC2 fixture texts (S14, S21)
- **consumes-from** `TOOL-dWellOiledMachine-102` — §4 Evidence's citations (S15)
- **consumes-from** `TOOL-dWellOiledMachine-103` — §3 Edges and §4 Evidence (S1, S2, S17)
- **consumes-from** `TOOL-dWellOiledMachine-104` — §3 Edges, §4's fixture, §5, §10 and the S2 and AC2 fixture texts (S1, S14, S21)
- **consumes-from** `TOOL-dWellOiledMachine-105` — §4 Evidence's citations (S15)
- **consumes-from** `TOOL-dWellOiledMachine-106` — §3 Edges and §4 Evidence (S4, S5, S17)
- **consumes-from** `TOOL-dWellOiledMachine-107` — §3 Edges, §4's fixture, §5, §10 and the S2 and AC2 fixture texts (S4, S14, S21, S22)
- **consumes-from** `TOOL-dWellOiledMachine-108` — S8, S9, S10, S11, S21, §4, AC8, AC10, AC11, AC15 and AC19 (S6 to S12, S16, S18, S19, S23, S24)
- **hands-off** `TOOL-dWellOiledMachine-116` — AC4's second clause, rewritten to count the two full paths S6 writes into 108 AC8 and the bare pathspec as gone (round-6 promotions audit, finding 1)
- **hands-off** `TOOL-dWellOiledMachine-117` — AC4's first clause and §4 Evidence, which ask git for the two files at their repository paths and record why (round-6 promotions audit, finding 9)
- **hands-off** `TOOL-dWellOiledMachine-118` — AC4's red case and §4 Evidence, which name a reverted S6 and record the reading that shows it red (round-6 promotions audit, finding 18)
- **hands-off** `TOOL-dWellOiledMachine-119` — AC6's first clause and red case, which run the walk over the two repository paths (round-6 promotions audit, finding 21)
- **hands-off** `TOOL-dWellOiledMachine-120` — S6, §5's risks line and §7, which quote every path to the two unbuilt fixtures that the cross-read writes into a criterion (round-6 promotions audit, finding 17)
- **hands-off** `TOOL-dWellOiledMachine-121` — S10, S11, S12, S19, §4, §6's preamble, AC3, AC6 to AC9, AC12, AC14, AC16 and §10, amended before this unit's own amendments land (round-6 promotions audit, findings 2, 3, 4, 6, 7, 8, 10, 11, 13, 15, 22, 24, 25 and 27)

## 4. Design

### The walk (S10 to S12)

108 S10 has 90 AC20 run this walk over the two files, its code span on one line:

`python -c "import ast,sys;T=[(f,ast.parse(open(f,encoding='utf-8').read())) for f in sys.argv[1:]];[print(f,n.lineno) for f,t in T for n in ast.walk(t) if isinstance(n,(ast.List,ast.Tuple)) and n.elts and isinstance(n.elts[0],ast.Constant) and n.elts[0].value=='bash'];print('subprocess calls',sum(isinstance(c,ast.Call) and isinstance(c.func,ast.Attribute) and isinstance(c.func.value,ast.Name) and c.func.value.id=='subprocess' for f,t in T for c in ast.walk(t)))"`

The walk exempts nothing. A `bash`-led literal passed to `resolve_shell_argv`, inline or held in a
variable, is flagged, because that function (`tools/govkit/govkit.py@05ab0d1f8:1200`) returns its argv
unchanged, still led by a bare `bash`, when no bash resolves. 90 S20 prescribes `resolve_bash()`
(`tools/lib/resolve_bash.py@05ab0d1f8:15`), whose call leads the argv and is not a literal.

It prints `<file> <line>` per bare argv literal, then `subprocess calls <k>`. 108 AC10 reads: "When 90
AC20's walk runs over `'tools/runtime/supervise.py' 'tools/memory-tree/door_fixture.py'`, it prints
exactly one line, `subprocess calls <k>` with `k` of 1 or more; over a scratch copy of
`'tools/runtime/supervise.py'` holding S10's six staged cases it prints six `<file> <line>` lines
before that one; over a scratch file whose only spawn is `subprocess.run([resolve_bash(s), s])` it
prints only `subprocess calls 1`, and over one whose only spawn is
`subprocess.run(resolve_shell_argv(["bash", "x"]))` it prints one `<file> <line>` line before it;
`grep -c "isinstance(n,(ast.List,ast.Tuple))"` prints 1 over `<spec 90>` and 0 over `<spec 94>`,
`grep -c "not in ok"` prints 0 over `<spec 90>`, and the first count prints 0 over
`<AC1 of spec 97>`. Red when: a variable-held, keyword or concatenated argv passes, a
`resolve_shell_argv` form passes, the `resolve_bash` form reads as bare, or the walk is spelled in
two specs."

### What the walk does not check (the sub-head S10 adds to 108 §4)

- An argv whose first element is not the literal `'bash'`: a name such as `BASH`, `'bash.exe'`, or a
  path to bash.
- A command string run with `shell=True`, `os.system` or `os.exec*`.
- A `bash`-led literal that is never spawned, such as a list of candidate names or a self-test's
  fixture rows, which it flags as a false red that surfaces as a deviation and passes nothing wrong.

### The predicate (S13, S20)

98 §4's function took S13's `_SUBJ` cache and S20's trailer-aware attribution at wave 3a; wave 5a
then found A by the amended spec's §9 in place of S20's attribution read (98 S4, 98 §8 F2). Spec 98's
§4 holds the function, and no copy is spelled here. `_SUBJ` is the cache `build_commit` consults when
the caller declares it (`tools/unattended/lib-unattended.sh:1226` at 05ab0d1f8), built the way
`tools/unattended/check-pass-order.sh:275` builds it.

### Citations rewritten (S15 to S17)

| Finding | Spec | Cited now | Becomes |
|---|---|---|---|
| 6 | 99 | `spec-95.md:50-53` | 95 S3 |
| 6 | 99 | `spec-95.md:120-122` | dropped; the sentence names 95 §5's lines |
| 6 | 102 | `spec-96.md:50-53` | 96 S4 |
| 6 | 102 | `spec-96.md:179-181` | dropped; the sentence names AC5 |
| 6 | 105 | `spec-97.md:135-140` | 97 S24 |
| 6 | 105 | `spec-97.md:225-226` | dropped; the sentence names 97 §5's risks line |
| 15 | 98 | the three `spec-9N.md:` ranges | dropped; the sentence names 95 AC2, 96 AC5 and 97 AC15 |
| 15 | 108 | "at 96's lines 20 and 124" | "in 96's §1 Goal and its first rejected alternative" |
| 24 | 100 | `spec-95.md:136-140`, `:129-130` | dropped; the sentence names 95 AC2 and 95's §6 preamble |
| 24 | 100 | `RUN.md:30` | RUN.md's `base:` fact |
| 24 | 100 | `spec-95.md:29-53` | 95 S1 to S3 |
| 24 | 103 | `spec-96.md:179-181`; "prints lines 150 and 179" | dropped; "`grep -c "<BASE>"` over spec 96 prints 2" |
| 24 | 106 | `spec-97.md:295-297`; "prints lines 234 and 295"; `spec-97.md:199-206` | dropped; "`grep -c "<BASE>"` over spec 97 prints 2"; dropped |

### Evidence

Each finding's evidence is its row of the report's appendix, which its skeptic re-read and confirmed.
Probes re-run for this spec on 2026-10-27, at HEAD 05ab0d1f8:

- The walk above, re-run 2026-10-27 over scratch files, printed the direct list, the list held in a
  variable, the `args=` keyword, the walrus target, the `+` operand, the tuple and the list split
  across lines, then `subprocess calls 7`. Over `["bash.exe", "x"]` and `[BASH, "x"]` it printed only
  the count line. Over `subprocess.run(resolve_shell_argv(["bash", "x"]))`, and over the same call
  with the list held in a variable, it printed one line each, and over
  `subprocess.run([resolve_bash(s), s])` only the count line. Over `tools/run-gates/held_halves.py`
  at 63dbec5e8 it printed lines 129, 516, 518, 519, 520 and 543, then `subprocess calls 1`: line 129
  is a row argv, `["bash", SHIM, "--leg"] + list(...)`, that reaches a spawn later, and lines 516 to
  543 are self-test fixture rows and a comparison literal that are never spawned, the last 'does not
  check' bullet's class.
- `test_no_bare_bash_argv` is defined at `tools/run-gates/measure_legs.py:2682`; it limits itself to
  `subprocess.<attr>` calls, unwraps `ast.BinOp` and asserts `calls >= 3` (S11).
- `build_commit` over `HEAD~100..HEAD`, 1081 commits once main's landings are counted, took 5 m 04 s
  with no `_SUBJ` and 1.2 s with `_SUBJ` filled from one `read_attribution_tokens` pass (S13).
- On a scratch history whose amendment of spec 97 carries `Pass: TOOL-dWellOiledMachine-108` and a
  subject naming no unit, 98's predicate as it stood read every unit as unordered and the
  token-attributed function read every unit as ordered (S20).
- A scratch copy of spec 96 with 103 S2 and 104 S1 applied, and of spec 97 with 106 S2 and 107 S1,
  each counted the loader 2 times whole and 1 time in the §6 preamble (S2, S3, S5).
- `git ls-files --error-unmatch lib-unattended.sh` exited 1 from the root and the full path exited 0
  (S7).
- `<S1 of spec 90>` counts `TOOL-dWellOiledMachine-93` 0 times and `re-render` once (S19). Spec 93's
  §7 and Files touched count `kit/dogfood doc parity` and `tools/memory-tree/README.md` 0 times
  (S24).
- `grep -c "<BASE>"` prints 2 over spec 96 and 2 over spec 97 (S17).
- From the repository root at 63dbec5e8,
  `git ls-files --error-unmatch supervise.py door_fixture.py` exits 1 because neither file sits at the
  root, and the same command over `tools/runtime/supervise.py` and `tools/memory-tree/door_fixture.py`
  exits 1 because units 90 and 94 have not built them; AC4 runs after both have (finding 9).
- 108 AC8 as committed at 63dbec5e8 counts each full path 0 times and `error-unmatch supervise.py`
  once, and a scratch copy with S6 applied counts 1 and 0, so a reverted S6 turns AC4 red: no green
  path through AC4 restores a bare pathspec (finding 18).
- A scratch copy of spec 90 whose S1 is 95 S1's text, built 2026-10-27, counts `tree-wide re-render`
  0 times and `TOOL-dWellOiledMachine-93` once in `<S1 of spec 90>`, so a key on the unit id reads 1
  whether or not 108 S17 was applied (finding 3).

### Files touched (estimate)

- `memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-98.md`
- `memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-99.md`
- `memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-100.md`
- `memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-101.md`
- `memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-102.md`
- `memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-103.md`
- `memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-104.md`
- `memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-105.md`
- `memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-106.md`
- `memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-107.md`
- `memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-108.md`
- `memory/builds/dWellOiledMachine/README.md` (re-rendered by
  `python tools/memory-tree/gen_build_index.py --write`, since eleven rev cells move)

### Alternatives rejected

- **Two batches.** Findings 15 and 24 each amend specs on both sides of every split by spec, and
  every split shares the README render (§1).
- **The walk restricted to `subprocess.<attr>` calls, as `test_no_bare_bash_argv` is (S10).** It
  misses the variable-held argv and the dict row at `tools/run-gates/held_halves.py:129`, whose argv
  reaches a spawn later.
- **Only a measured figure in 98 §5, without the cache (S13).** It prices the walk and leaves the
  minutes in every one of about 25 calls.
- **The rev bumps at this unit's own pass.** It is order 72, after every unit it corrects has built.

## 5. Production-readiness checklist

- security — N/A — spec text and criteria change; S14 keeps two fixture runs from deleting each
  other's repository.
- perf / scale — S13 takes each predicate call from minutes to about a second on a window of a
  thousand commits.
- error / empty / loading states — S11's count line makes a walk that parsed no spawn read red; S22's
  fixture exits 1 on an AC15 with no loop.
- observability — the walk prints each bare argv's file and line.
- risks — a build run that skips M2's cross-read builds units 90 to 97 on uncorrected text; AC17 is
  red at this unit's pass in that case. An untracked path written unquoted into a criterion's code
  span of an OPEN spec reds the `spec tokens` paths join, and `--dispatch` refuses every unit while it
  does, until the unit that builds the file has built it; S6 quotes every path of this kind that the
  cross-read writes.
- testing — AC1 to AC17.
- migration — none.
- user docs — none: no verb or key a user types changes.

## 6. Acceptance criteria

`<spec N>` is `memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-N.md`,
`<X of spec N>` is the bullet labelled X of that spec, from its label to the next column-0 `- **`
label or heading, flattened with `tr -s '\n ' ' '`, `<§4 of spec N>` is
`awk '/^## 4\./{p=1;next} /^## 5\./{p=0} p' <spec N> | tr -s '\n ' ' '`, `<Fixture of spec N>` is
`awk '/^### Fixture/{p=1;next} /^### |^## [0-9]+\./{p=0} p' <spec N>`, and `<loader>` is the pattern
`sed -n '/^check_amended_before_built() {/,/^}/p'`. Each command runs from the repository root, and
the predicate is loaded as TOOL-dWellOiledMachine-98 §6 states. Each criterion runs at this unit's
pass, after units 90 to 114 have built.

- **AC1** — When `grep -c 'consumes-from\*\* .TOOL-dWellOiledMachine-104.'` runs over `<spec 103>`,
  `grep -c 'hands-off\*\* .TOOL-dWellOiledMachine-103.'` over `<spec 104>`,
  `grep -c 'consumes-from\*\* .TOOL-dWellOiledMachine-107.'` over `<spec 106>` and
  `grep -c 'hands-off\*\* .TOOL-dWellOiledMachine-106.'` over `<spec 107>`, each prints 1.
  Red when: the shared loader string joins two specs with no declared edge.
- **AC2** — When `<§4 of spec 103>` and `<§4 of spec 106>` are each piped to
  `grep -c "once on the first line of §4's fixture"`, each prints 1.
  Red when: the second copy of the loader is recorded nowhere.
- **AC3** — When `<Fixture of spec 96>` and `<Fixture of spec 97>` are each piped to
  `grep -c "<loader>"`, each prints 1.
  Red when: a fixture's loader line was stripped to make a whole-file count read 1.
- **AC4** — When
  `git ls-files --error-unmatch 'tools/runtime/supervise.py' 'tools/memory-tree/door_fixture.py'`
  runs, it exits 0; `<AC8 of spec 108>` piped to `grep -c "tools/runtime/supervise.py"`, to
  `grep -c "tools/memory-tree/door_fixture.py"` and to `grep -c "only a file at the repository root"`
  each prints 1, and piped to `grep -c "error-unmatch supervise.py"` prints 0; and
  `<§4 of spec 108>` piped to `grep -c "error-unmatch lib-unattended.sh"` prints 1; and
  `<S8 of spec 108>` and `<S10 of spec 108>` are each piped to
  `grep -c "'tools/runtime/supervise.py' 'tools/memory-tree/door_fixture.py'"`, each printing 1, and
  to `grep -oE "(^|[^'\"])tools/(runtime/supervise|memory-tree/door_fixture)[.]py" | grep -c .`, each
  printing 0.
  Red when: AC8 keeps a bare pathspec, which exits 1 even after both files are tracked, or S6 is
  reverted, which leaves no full path in 108 AC8, or 108 S8 or S10 leaves a fixture path unquoted.
- **AC5** — When `<§4 of spec 108>` is piped to `grep -c "0 for each full path and 1 for each bare name"`,
  it prints 1.
  Red when: the base reading of AC12's red case is not recorded.
- **AC6** — When 97 S1's walk runs, as 97 S1 spells it, over
  `'tools/runtime/supervise.py' 'tools/memory-tree/door_fixture.py'`, it prints one line matching
  `^subprocess calls [1-9]`; `grep -c "isinstance(n,(ast.List,ast.Tuple))"` prints 1 and
  `grep -c "not in ok"` prints 0 over `<spec 97>`; `<S10 of spec 108>` piped to
  `grep -c "test_no_bare_bash_argv"` prints 1; and `grep -c "^### What the walk does not check"` over
  `<spec 108>` prints 1; `awk '/^## 10\./{p=1} p' <spec 108>` piped to
  `grep -c "test_no_bare_bash_argv"` prints 1 or more; and `<AC8 of spec 94>`,
  `<S1 of spec 97>` and `<AC1 of spec 97>` each piped to
  `grep -c "exactly the line .subprocess calls"` print 1 and to
  `grep -cE "prints nothing|expecting no output"` print 0.
  Red when: the walk reads no spawn, or 97 S1 records the narrower walk, or it runs over a bare
  name, which raises `FileNotFoundError` from the root and prints no count line, or a consumer of the
  walk still expects no output.
- **AC7** — When 97 S1's walk runs over a scratch copy of `'tools/runtime/supervise.py'` holding
  S12's six staged cases, it prints six `<file> <line>` lines and the count line; over a scratch file
  whose only spawn is `subprocess.run([resolve_bash(s), s])` it prints only `subprocess calls 1`;
  over a scratch file whose only spawn is `subprocess.run(resolve_shell_argv(["bash", "x"]))`, and
  over one holding `argv = ["bash", "x.sh"]; subprocess.run(resolve_shell_argv(argv))`, it prints one
  `<file> <line>` line before `subprocess calls 1`; `<AC10 of spec 108>` piped to
  `grep -c "isinstance(n,(ast.List,ast.Tuple))"` prints 1 and to `grep -c "isinstance(n.args"` prints
  0; and `<S10 of spec 108>` and `<AC8 of spec 94>` are each piped to `grep -cF "cmd = ['bash'"`,
  `grep -cF "args=['bash'"` and `grep -cF "] + y"`, each printing 1.
  fixture: four scratch Python files in the run's scratch directory.
  Red when: a variable-held, keyword or concatenated argv passes, a `resolve_shell_argv` form passes
  though it can spawn a bare `bash`, the `resolve_bash` form reads as bare, or 108 S10 and 94 AC8
  keep three staged cases.
- **AC8** — When `grep -c "declare -A _SUBJ"` and `grep -c "1081-commit window"` run over
  `<spec 98>`, each prints 1, and `grep -c "read_attribution_tokens --reverse"` prints 0; and
  `grep -c "tools/unattended/lib-unattended.sh@05ab0d1f8:1149"` over `<spec 98>` prints 1.
  Red when: the predicate walks uncached, or A is read from attribution tokens, which `Pass: none`
  blanks.
- **AC9** — When `grep -c 'mktemp -d'` runs over `<spec 96>` and `<spec 97>`, each prints 1, and
  over `<spec 101>`, which records spec 95's fixture, it prints 1 or more, and
  `grep -c 'rm -rf "$fx"; git init'` over each prints 0; and when
  `s=$(awk '/^### The fixture/{p=1;next} /^### |^## [0-9]+\./{p=0} p' <spec 101> | sed -n '/^eval/,/^cd - /p'); for i in 1 2; do bash -c "$s" | grep -cE '^(before 0|after 1|unbuilt 1)$' & done; wait`
  runs, it prints `3` twice; and `grep -c 'abb95.XXXXXX'` over `<spec 101>`, `grep -c 'abb96.XXXXXX'`
  over `<spec 104>` and `grep -c 'abb97.XXXXXX'` over `<spec 107>` each print 2 or more, and
  `grep -c "never share a repository"` over each of the three prints 1.
  fixture: two git repositories, each in its own fresh `abb95.XXXXXX` under `%TEMP%` directory.
  cost: about a minute.
  Red when: two runs share one repository and one deletes the other's commits.
- **AC10** — When `grep -cE 'spec-9[5-7]\.md:[0-9]'` runs over `<spec 98>`, `<spec 99>`,
  `<spec 100>`, `<spec 102>`, `<spec 103>`, `<spec 105>` and `<spec 106>`, each prints 0;
  `grep -c "prints lines"` over `<spec 103>` and `<spec 106>` and `grep -c "RUN.md:30"` over
  `<spec 100>` each print 0; and `grep -c "lines 20 and 124"` over `<spec 108>` prints 0.
  Red when: a line citation of an open spec stays a few lines off.
- **AC11** — When `<AC14 of spec 97>` is piped to `grep -c "exactly 1"`, it prints 1;
  `<AC12 of spec 97>` piped to `grep -c "SEV · "` prints 0; and `<S21 of spec 108>` piped to
  `grep -c "AC14"` prints 1.
  Red when: one disposition row is counted by two criteria of spec 97.
- **AC12** — When `<AC15 of spec 108>` is piped to `grep -c 'grep -c "tree-wide re-render"'`, it
  prints 1, and to `grep -c 'grep -c "TOOL-dWellOiledMachine-93"'` and `grep -c 'grep -c "re-render"'`
  it prints 0; and `<S17 of spec 108>` piped to
  `grep -c "refreshed by TOOL-dWellOiledMachine-93's tree-wide re-render"` prints 1.
  Red when: AC15's first clause reads 1 whether or not 108 S17 was applied.
- **AC13** — When `awk '/^## 10\./{p=1} p'` over `<spec 101>`, `<spec 104>` and `<spec 107>` is each
  piped to `grep -c "routed_commits.py"`, each prints 1.
  Red when: a reuse audit still says no history-fixture seam exists.
- **AC14** — When the script under spec 97's `### Fixture` runs, it prints `ordered []`, `late [94]`
  and `unamended [94]`; and `<Fixture of spec 97>` piped to
  `grep -c "^loop() { r=\"\"; for n"` prints 0 and to `grep -c "AC15"` prints 1 or more.
  fixture: a git repository in a fresh `abb97.XXXXXX` under `%TEMP%` directory, removed when the script
  exits.
  Red when: the fixture re-types AC15's loop, so a wrong list in AC15 cannot turn AC16 red.
- **AC15** — When `awk '/^### Files touched/{p=1;next} /^#/{p=0} p' <spec 108> | grep -c "RUN.md"`
  runs, it prints 1, and `<S11 of spec 108>` piped to `grep -c "park entry"` prints 1.
  Red when: F1's run-state write is missing from the write set.
- **AC16** — When `<AC11 of spec 108>` is piped to `grep -c "kit/dogfood doc parity"` and to
  `grep -cF "Files touched/{p=1;next}"`, each prints 1, and the two counts it adds print 1 each
  over `<spec 96>`, which records what spec 93 would have said.
  Red when: S11's edits, recorded for spec 93 in 96 S3, are skipped and AC11 still passes.
- **AC17** — When
  `for n in 98 99 100 101 102 103 104; do awk '/^## 9\./{p=1;next} /^## 10\./{p=0} p' <spec $n> | tr -s '\n ' ' ' | grep -q "wave 3a spec pass applies.*TOOL-dWellOiledMachine-115 S" || echo $n; done`
  runs, it prints nothing, and `grep -c '^\*\*Status:\*\* WONTDO' <spec 92>` prints 1.
  Red when: a spec this batch amends, whose earliest reached unit is CLOSED, records no wave 3a
  amendment by this unit and the loop prints that spec, or unit 92 is no longer WONTDO, so the order
  of the amendments of specs 105 to 108, which §8 F1 retired as moot, matters again.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `recall floor` · `recall floor arms` · `tier2-review self-test` · `policy fixtures`

`spec tokens` grades every word of an acceptance code span of an OPEN spec, and S6's quoted paths are
words it skips (`NOT_A_TOKEN`), so the leg stays green before units 90 and 94 build the files.

No arm is added or moved at this unit's pass: each criterion is a probe or a grep, and the arms the
amended units declare stay on their own §7 lines.

## 8. Open questions

- **F1 — How is AC17 settled, whose loop names units 90, 92 and 93 as built?** Units 90 and 93 are
  CLOSED, built at cd9a7e690 and 4ab47571e; this batch amended specs 98 to 104 at b1b9c4771, the
  wave 3 pass, after both, so those seven calls can only read red. The ordering was missed because
  the run built both units before the amendment tree's spec passes ran, ahead of M2's cross-read.
  The amendments correct spec text of unbuilt units, which no code unit 90 or 93 built reads. Unit
  92 is WONTDO, retired as moot by RUN.md's rescope entry of 2026-12-13T08:29:02Z, so the calls for
  specs 105 to 108 can never hold. (a) observe each of specs 98 to 104 recording this unit's wave 3a
  amendment, and retire the unit-92 calls as moot, observing that unit 92 stays WONTDO; (b) keep the
  loop; (c) delete AC17. RESOLVED (agent, 2026-12-17, delegated): (a).
  options: (a) > (c) > (b) · pick: (a) · admitted-by: principle.p18
- **F2 — What does AC14 expect, now that 97 AC15's loop calls unit 94 alone?** The fixture runs that
  loop, read from spec 97, and wave 5b narrowed it to unit 94 (97 §8 F4), so the `unamended` case
  printed `unamended [94]` at d067236a0, run from the repository root. (a) AC14 expects
  `unamended [94]`, as 97 AC16 does; (b) keep `unamended [91 92 93 94]`, which can only read red;
  (c) re-type a loop over 91 to 94 in the fixture, which this unit's S22 forbids. RESOLVED (agent,
  2026-12-17, delegated): (a).
  options: (a) > (c) > (b) · pick: (a) · admitted-by: principle.p18
- **F3 — Where do AC6, AC7, AC9 and AC16 read, whose text was to land in CLOSED specs 90, 93 and
  95?** Spec 90's AC20 never took the walk (TOOL-dWellOiledMachine-97 S1 supersedes it), spec 93's
  §7 and Files touched never took S11's text (TOOL-dWellOiledMachine-96 S3 records it), and spec 95's
  fixture lives in TOOL-dWellOiledMachine-101, so each clause over those specs can only read red.
  (a) each clause reads the live spec carrying the superseding text, 97 S1, spec 96 and spec 101;
  (b) keep them, red-only; (c) delete the clauses. (a) keeps each criterion's observation where the
  text now lives. RESOLVED (agent, 2026-12-17, delegated): (a).
  options: (a) > (c) > (b) · pick: (a) · admitted-by: principle.p18
- **F4 — How are §4's two code cites and AC8's pattern restated, when other specs' criteria grep
  them?** TOOL-dWellOiledMachine-96's pin pass read the code at HEAD 2026-12-17: `resolve_shell_argv`
  has left `tools/govkit/govkit.py` for `tools/govkit/upgrade_steps.py#resolve_shell_argv` and
  refuses, and `tools/lib/resolve_bash.py` no longer defines `resolve_bash`; at 05ab0d1f8 the two
  cited lines held both functions as §4 describes them, and spec 108 §9 states the first as read at
  HEAD. AC8 greps spec 98 for its cite of `read_attribution_tokens`, which the same pass pins to
  05ab0d1f8. TOOL-dWellOiledMachine-121 AC4 greps this spec for the bare `govkit.py` line cite, and
  121 AC10 and TOOL-dWellOiledMachine-126 AC7 grep spec 98 and this AC8 for the bare
  `lib-unattended.sh` one; both specs lie outside the pass. (a) pin both §4 cites to 05ab0d1f8, where
  §4's reading held, and set AC8's pattern to spec 98's pinned form, the matching patterns in specs
  121 and 126 owed to the next spec pass over them; (b) cite both by symbol at HEAD, rewriting what
  §4 says the functions do, which spec 108 already states; (c) keep the bare lines, which the
  positional leg refuses in an open spec. RESOLVED (agent, 2026-12-17, delegated): (a).
  options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, the round-5 promotions audit's 24 medium and low findings
  batched.
- rev-2 · 2026-10-27 · §3 · Edges: the reciprocal of each edge the spec audit of the round-6
  promotions' promoted units declare on this unit, mirrored from TOOL-dWellOiledMachine-116, TOOL-dWellOiledMachine-117, TOOL-dWellOiledMachine-118, TOOL-dWellOiledMachine-119, TOOL-dWellOiledMachine-120, TOOL-dWellOiledMachine-121.
- rev-3 · 2026-12-17 · S6, S10, S11, S12, S19, §3, §4, §5, §6's preamble, AC3, AC4, AC6 to AC9,
  AC12, AC14, AC16, §7, §10 · the amendment tree's wave 2 spec pass applies, in roster order, the
  round-6 promotions audit's units: TOOL-dWellOiledMachine-116 (finding 1: AC4 counts the two full
  paths in 108 AC8 and the bare pathspec as gone), TOOL-dWellOiledMachine-117 (finding 9: AC4 asks
  git for the two quoted repository paths, §4 Evidence records the root reading),
  TOOL-dWellOiledMachine-118 (finding 18: AC4's red case names a reverted S6, §4 Evidence records
  the reading), TOOL-dWellOiledMachine-119 (finding 21: AC6 runs the walk over the two quoted
  repository paths, its red case names a bare name), TOOL-dWellOiledMachine-120 (finding 17: S6
  quotes every fixture path it writes into 108 AC8, S8, S9 and S10, AC4 reads 108 S8 and S10, §5's
  risks line and §7 state the class, the consumes-from line to TOOL-dWellOiledMachine-108 gains S8
  and S9) and TOOL-dWellOiledMachine-121 (findings 2, 3, 4, 6, 7, 8, 10, 11, 13, 15, 22, 24, 25 and
  27: the walk exempts nothing, S11 and every walk consumer expect the count line, S19 and AC12 key
  on `tree-wide re-render`, the `<§4 of spec N>` slice is flattened, `<Fixture of spec N>` closes the
  fixture range, §4 Evidence, AC6 to AC9, AC16 and §10 as its §4 spells them). Later units land on
  earlier units' text: AC4's clauses are 117's, 116's, then 120's, and its red case is 118's with
  120's clause appended; AC6's first clause and red case are 119's, with 121's clauses and red-case
  clause after them. M3 fold: 121 §4's AC7 row ends with the sentence "Fixture: four scratch Python
  files in the run's scratch directory."; it is set as AC7's own `fixture:` line, the field
  TEMPLATE-SPEC names and AC7 already carried, with its words unchanged.
- rev-4 · 2026-12-17 · S13, S20, §3, §4, AC8, AC17, §8 · the amendment tree's wave 5a: spec 98's
  §4 now finds A by the amended spec's §9, so §4 points at spec 98 in place of its copy, S13 and S20
  say so, AC8 reads spec 98 and counts the token read gone, and §3 names spec 98's §4; by F1 AC17's
  unit-90 and unit-93 calls become revision-log observations and its unit-92 calls retire as moot
  (2026-12-17-prompt-TOOL-dWellOiledMachine-98-ordering-brief).
- rev-5 · 2026-12-17 · AC9 · the amendment tree's wave 5b points AC9's script at spec 101: spec 95
  is CLOSED and its fixture is recorded in TOOL-dWellOiledMachine-101 under `### The fixture`, so
  AC9's first `sed -n` range reads that sub-head of spec 101 in place of spec 95's, which names a
  sub-head no spec carries (2026-12-17-prompt-TOOL-dWellOiledMachine-97-spec-pass-brief).
- rev-6 · 2026-12-17 · AC6, AC7, AC9, AC14, AC16, §8 · the amendment tree's wave 5c applies the
  wave 5c brief's item 4: the re-copied fixture prints `unamended [94]` over 97 AC15's narrowed loop,
  so AC14 expects it (F2); and by its acceptance, no criterion reads a CLOSED spec for amended text,
  so AC6 and AC7 run 97 S1's walk, AC9 reads spec 101 for spec 95's fixture and AC16 reads spec 96
  for spec 93's (F3) (2026-12-17-prompt-TOOL-dWellOiledMachine-94-spec-pass-brief).

## 10. Reuse audit

Each item extends the seam its finding names: the walk modelled on `test_no_bare_bash_argv`
(`tools/run-gates/measure_legs.py:2682`), which it leaves unchanged: that guard reads its own file
and asserts at least three calls, and the walk reads the two fixture files and asserts one (S10 to
S12); `build_commit`'s `_SUBJ` cache and
`read_attribution_tokens` (`tools/unattended/lib-unattended.sh:1149`), as
`tools/unattended/check-pass-order.sh:275` uses them (S13, S20); `mktemp -d` with an exit trap for
the fixtures (S14); and spec 108's own slice convention for every criterion. The probe
`python tools/codebase-map/reuse_lookup.py "flag a subprocess argv that opens with a bare bash
literal"` ranked `resolve_bash` and `resolve_shell_argv` among name-stem hits and no argv guard,
which the grep for `test_no_bare_bash_argv` found instead. The probe for "build a scratch git
repository fixture from an ordered list of commits" ranked name stems only; `build_fixture` in
`tools/memory-tree/routed_commits.py:387` was found by reading, and S21 records it. No item mints a
module.

Recall terms used: `python tools/memory-recall/query.py "how is a promoted spec criterion that is
green before its build made red at base" --terms "criterion green at base bare name full path grep
count flattened slice red case rewrite"`
