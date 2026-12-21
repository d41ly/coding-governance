# TOOL-dWellOiledMachine-88 — runlog verify's `pruned` test names its population and reads each file's first parseable line as its head

**Status:** CLOSED · rev-3 · 2026-12-05 · node a · Tier-2 · base 0689e7fa · streams tooling · order 4 · advances TOOL-dWellOiledMachine-62

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 |
| [2026-10-27-build-TOOL-dWellOiledMachine-88-deviation-881.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-88-deviation-881.md) | deviation | — |
| [2026-12-05-build-TOOL-dWellOiledMachine-88-acceptance-ledger.md](../build/2026-12-05-build-TOOL-dWellOiledMachine-88-acceptance-ledger.md) | journal | — |
| [2026-12-05-build-TOOL-dWellOiledMachine-88-widen-10.md](../build/2026-12-05-build-TOOL-dWellOiledMachine-88-widen-10.md) | widen | — |
| [2026-12-05-build-TOOL-dWellOiledMachine-88-widen-11.md](../build/2026-12-05-build-TOOL-dWellOiledMachine-88-widen-11.md) | widen | — |
| [2026-12-05-build-TOOL-dWellOiledMachine-88-widen-12.md](../build/2026-12-05-build-TOOL-dWellOiledMachine-88-widen-12.md) | widen | — |
| [2026-12-05-build-TOOL-dWellOiledMachine-88-widen-13.md](../build/2026-12-05-build-TOOL-dWellOiledMachine-88-widen-13.md) | widen | — |
| [2026-12-05-build-TOOL-dWellOiledMachine-88-widen-7.md](../build/2026-12-05-build-TOOL-dWellOiledMachine-88-widen-7.md) | widen | — |
| [2026-12-05-build-TOOL-dWellOiledMachine-88-widen-8.md](../build/2026-12-05-build-TOOL-dWellOiledMachine-88-widen-8.md) | widen | — |
| [2026-12-05-build-TOOL-dWellOiledMachine-88-widen-9.md](../build/2026-12-05-build-TOOL-dWellOiledMachine-88-widen-9.md) | widen | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-88-deviation-1589.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-88-deviation-1589.md) | deviation | — |
| [2026-12-05-prompt-TOOL-dWellOiledMachine-88-1-prompt-writer.md](../prompts/2026-12-05-prompt-TOOL-dWellOiledMachine-88-1-prompt-writer.md) | log | — |
| [2026-12-05-prompt-TOOL-dWellOiledMachine-88-3-spec-writer.md](../prompts/2026-12-05-prompt-TOOL-dWellOiledMachine-88-3-spec-writer.md) | log | — |
| [2026-12-05-prompt-TOOL-dWellOiledMachine-88-frozen-72-brief.md](../prompts/2026-12-05-prompt-TOOL-dWellOiledMachine-88-frozen-72-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dWellOiledMachine-80-spec-audit.md](../reviews/2026-10-27-review-TOOL-dWellOiledMachine-80-spec-audit.md) | spec-audit | TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-90 |
| [2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md) | diff-review | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 TOOL-dWellOiledMachine-975 TOOL-dWellOiledMachine-976 TOOL-dWellOiledMachine-977 TOOL-dWellOiledMachine-978 TOOL-dWellOiledMachine-979 TOOL-dWellOiledMachine-980 TOOL-dWellOiledMachine-981 TOOL-dWellOiledMachine-982 TOOL-dWellOiledMachine-984 TOOL-dWellOiledMachine-990 TOOL-dWellOiledMachine-991 TOOL-dWellOiledMachine-992 TOOL-dWellOiledMachine-993 |

<!-- /gen:spec-records -->

## 1. Goal

Promoted from the spec audit of the round-1 promotions
(`memory/builds/dWellOiledMachine/reviews/2026-10-27-review-TOOL-dWellOiledMachine-63-spec-audit.md`),
finding 61, item H7, at HIGH, the skeptic's corrected fix; item H7 also carries finding 41, which
TOOL-dWellOiledMachine-86 closes. TOOL-dWellOiledMachine-72 S1 requires every producer file "the run's
commitment draws on" to begin with a line whose `t` is later than the run's start. Nothing records
which producers a commitment drew on: the commitment holds only a sha256 and a count
(`tools/runlog/record.py#measure_commitment`), and the model is rebuilt from the journal now. Retention
(TOOL-dWellOiledMachine-16 S5) keeps every unparseable line, so a retained file's first line can carry
no `t`. Either way the predicate is undefined or false on a pruned journal, which yields the false
`mismatch` 72 exists to remove. This unit names the population and the head.

## 2. Scope (IN)

- **S1** — The population. 72 S1's test runs over every producer of `mdl.JOURNALS`
  (`tools/runlog/model.py#JOURNALS`) whose file `rl.PRODUCER_FILES[<producer>]` is present under the
  journal root: the producers `measure_commitment` hashes from (`tools/runlog/record.py#measure_commitment`).
  No "recorded prune" and no record of the commitment's producers is consulted, since no unit writes
  one. `check_pruned_head` (`tools/runlog/record.py#check_pruned_head`) already loops over exactly
  `mdl.JOURNALS` at 5401e493, so AC1's case pins this population. Observed by AC1.
- **S2** — The head. A file's head is its first line that `rl.parse_line` accepts, which holds a
  numeric `t` since `parse_line` refuses a line whose `t` is missing or not epoch seconds; lines
  before it that do not decode or do not parse are skipped, as `measure_commitment` skips them. At
  5401e493, `check_pruned_head` reads only a file's first line and returns None, so `mismatch`, when
  that line does not parse; this unit replaces that read with S2's forward read. A file holding
  lines of which none parses is treated as `check_pruned_head` treats an absent or zero-byte file
  (TOOL-dWellOiledMachine-86 S1, S2): it joins the `empty` list, imposes no condition, and the
  `pruned` why names it `; <producer> empty`; a journal whose every file is empty or holds no
  parseable line reads the all-empty why. A head whose `t` is not later than the run's start still
  returns None. Observed by AC2.
- **S3** — 72's S1 phrase superseded here. Spec 72 is CLOSED and stays frozen, so the correction
  lives in this spec. This unit's S1 and S2 supersede spec 72's S1 phrase "every producer file the
  run's commitment draws on"
  (`memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-72.md@341f2725:36-37`):
  S1 names the population that phrase left undefined, and S2 names each file's head. The
  supersession is recorded in spec 88, never in spec 72, and this unit's pass writes no file of spec
  72. Observed by AC3.

## 3. Non-goals (OUT)

- An empty or absent producer file is finding 41's, closed by TOOL-dWellOiledMachine-86.
- No change to the prune or to which lines it keeps: 16 S5 stands.
- No change to how a commitment is computed.

### Edges

- **consumes-from** `TOOL-dWellOiledMachine-72` — S1's `pruned` predicate, whose population and head this unit defines, and whose S1 phrase this unit's S3 supersedes here while spec 72 stays frozen
- **hands-off** `TOOL-dWellOiledMachine-90` — the population and head, combined with unit 86's empty-file reading in one case (finding 20)
- **hands-off** `TOOL-dWellOiledMachine-94` — §5's security line, which reads an unparseable line as deleted (finding 16)

## 4. Design

### Evidence

- `measure_commitment` iterates `mdl.JOURNALS`, reads `rl.PRODUCER_FILES[producer]` under the journal
  root, and skips a line that does not decode or that `rl.parse_line` refuses
  (`tools/runlog/record.py#measure_commitment`); `mdl.JOURNALS` is `("driver", "gates", "pushes")`
  (`tools/runlog/model.py#JOURNALS`).
- `rl.parse_line` raises ValueError for a line whose required `t` is missing or not epoch seconds
  (`tools/runlog/runlog_lib.py#parse_line`).
- `check_commitment` compares only `sha256` and `lines`, and on a difference returns `pruned` when
  `check_pruned_head` returns a why (`tools/runlog/record.py#check_commitment`).
- `check_pruned_head` loops over `mdl.JOURNALS`, lists an absent or zero-byte file in `empty`, reads
  each other file's first line only, and returns None when that line does not parse or its `t` is not
  later than the run's start (`tools/runlog/record.py#check_pruned_head`).
- 16 S5 keeps unparseable lines through the prune (`spec-16.md:64-66`).

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `unparseable-head`, `foreign-producer` | `tools/runlog/selftest.py` cases | none |

### Files touched (estimate)

- `tools/runlog/record.py`: S2, in `check_pruned_head`
- `tools/runlog/selftest.py`: the two cases

### Alternatives rejected

- **Recording the commitment's producers in the record.** The finder's fix the skeptic rejected: it
  changes the committed record's grammar and still leaves every record rendered before it without
  the list.

## 5. Production-readiness checklist

- security — an edit among the remaining parseable lines stays `mismatch`.
- perf / scale — one forward read per producer file until its first parseable line.
- error / empty / loading states — S2 sends a file with no parseable line to `check_pruned_head`'s `empty` list, 86's empty-file reading.
- observability — the `pruned` line's `<why>` names the head instant S2 found.
- risks — none beyond 72 S3's stated limit.
- testing — AC1 to AC3 and the arm in §7.
- migration — none.
- user docs — none beyond 72's README section.

## 6. Acceptance criteria

- **AC1** — When the `foreign-producer` fixture case, on its §7 `New arm:` line, adds a `runtime.log` holding
  only old lines beside a pruned `driver.log`, `runlog.py verify <record>` prints `pruned` and exits 0.
  Red when: a producer outside `mdl.JOURNALS` decides the verdict.
- **AC2** — When the `unparseable-head` case puts a line with no `t` at the head of a pruned
  `driver.log`, `verify` prints `pruned —` naming the instant of the first parseable line and exits 0.
  Red when: the unparseable head makes the record read `mismatch`.
- **AC3** — When `grep -n "S1 and S2 supersede spec 72's S1" 2026-10-27-spec-TOOL-dWellOiledMachine-88.md`
  runs over this spec, it prints S3's supersession line; and when
  `git diff --name-only <pass-base>..HEAD | grep -c TOOL-dWellOiledMachine-72` runs at the pass's
  close, `<pass-base>` being the commit the pass starts from, it prints `0`.
  Red when: the supersession is missing from S3, or the pass writes a file of spec 72.

## 7. Gates

`runlog selftest` · `pre-push run-log line` · `run-gates run-log line` · `policy fixtures` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `recall floor` · `recall floor arms`

New arm: tools/runlog/selftest.py · covers AC1 AC2 · the two cases staged against `check_pruned_head` at 5401e493 reading each file's first line as its head · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of the round-1 promotions, finding
  61 (H7).
- rev-2 · 2026-10-27 · §3 · Edges: the reciprocal of each edge the spec audit of the round-2
  promotions' promoted units declare on this unit, mirrored from TOOL-dWellOiledMachine-94.
- rev-3 · 2026-12-05 · §1 · §2 S1 S2 S3 · §3 Edges · §4 Evidence · §4 Files touched · §5 · §6 AC3 · §7
  New arm · §10: spec 72 is CLOSED and frozen, so S3 supersedes its S1 phrase here instead of editing
  it, AC3 observes that supersession and a pass that writes no file of spec 72, Files touched drops
  the spec-72 row, S2 states its no-parseable-line case against unit 86's built `check_pruned_head`,
  and every `tools/runlog/` line citation is re-cited by symbol
  (2026-12-05-prompt-TOOL-dWellOiledMachine-88-frozen-72-brief).

## 10. Reuse audit

The seam extended is 72 S1's predicate, `check_pruned_head` (`tools/runlog/record.py#check_pruned_head`),
which `check_commitment` calls, given the population and the line skip `measure_commitment` already
uses (`tools/runlog/record.py#measure_commitment`), so the two readers of one journal agree. The probe `python tools/codebase-map/reuse_lookup.py "first parseable line time of
a journal file"` ranked `read_journal`, `check_line` and `render_line` (`tools/runlog/runlog_lib.py`);
`rl.parse_line` is the parser S2 reuses.

Recall terms used: `python tools/memory-recall/query.py "what does runlog verify say for a pruned
journal" --terms "runlog verify commitment pruned retention empty producer file head parseable t
JOURNALS PRODUCER_FILES"`
