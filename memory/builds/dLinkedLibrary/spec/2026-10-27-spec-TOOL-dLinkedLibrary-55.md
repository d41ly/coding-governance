# TOOL-dLinkedLibrary-55 — the micro-format gate's selftest runs the gate alone at a prefix that holds no `lib/`

**Status:** CLOSED · rev-3 · 2026-12-05 · node d · Tier-2 · base 5fede642 · streams tooling · order 4 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-54-promoted-fix-return.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-54-promoted-fix-return.md) | research | TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-20 |
| [2026-10-27-build-TOOL-dLinkedLibrary-55-deviation-551.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-55-deviation-551.md) | deviation | — |
| [2026-12-05-build-TOOL-dLinkedLibrary-55-acceptance-ledger.md](../build/2026-12-05-build-TOOL-dLinkedLibrary-55-acceptance-ledger.md) | journal | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-112 TOOL-dLinkedLibrary-113 TOOL-dLinkedLibrary-114 TOOL-dLinkedLibrary-115 TOOL-dLinkedLibrary-116 TOOL-dLinkedLibrary-117 |
| [2026-10-27-prompt-TOOL-dLinkedLibrary-54-promoted-fix-brief.md](../prompts/2026-10-27-prompt-TOOL-dLinkedLibrary-54-promoted-fix-brief.md) | research | TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-20 |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-55-1-prompt-writer.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-55-1-prompt-writer.md) | log | — |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-55-2-spec-writer.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-55-2-spec-writer.md) | log | — |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-55-build-brief.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-55-build-brief.md) | journal | — |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-55-revision-brief.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-55-revision-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-54-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-54-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-64 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 37 to 53
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-37-spec-audit.md`) confirmed
finding **id 12 at HIGH**, report item **H1**. Ids 3 and 17 shared the item, as `TOOL-dLinkedLibrary-54`
and `TOOL-dLinkedLibrary-56`; both are retired WONTDO (`e81f2014e`, `10573d883`), because
`TOOL-dLinkedLibrary-43`'s pass (`3c727a05f`) put the `region_sh` block inline in
`tools/check-microformats.sh`, and no file outside gov's library directory sources `tools/lib/region.sh`.

Id 12 is the grounding half of the item: `TOOL-dLinkedLibrary-43` grounded its re-point of
`tools/check-microformats.sh` in gov's own tree, and its AC5 and its §7 gate line observe nothing at
another prefix. No standing arm runs the shipped gate where `<prefix>/lib/` is absent, so a later edit
that swaps the inline block for a source of a file under `lib/` stays green in gov and fails in every
adopter.

This unit adds that arm to the suite that ships with the gate, `tools/check-microformats.test.sh`: it
copies the gate unit 43 left alone into a scratch prefix holding no `lib/` and runs it over the suite's
passing fixture, then runs a second copy whose inline `region_sh` block is replaced by a source of
`lib/region.sh`, the defect the arm exists to catch, and asserts it cannot run. It repairs
`TOOL-dLinkedLibrary-43` and builds at order 4.

## 2. Scope (IN)

- **S1** — The arm. `tools/check-microformats.test.sh` gains one arm after its existing ones: it copies
  `$GATE` (`tools/check-microformats.test.sh@7a61e363:64`) alone into `$TMP/pfx/kits/`, a directory
  holding no `lib/` at any depth above the copy inside `$TMP` (`tools/check-microformats.test.sh@7a61e363:65`),
  writes the suite's passing fixture into `$WORK` (`tools/check-microformats.test.sh@7a61e363:75`) with
  `tools/check-microformats.test.sh#fixture`, and runs `bash "$TMP/pfx/kits/check-microformats.sh"
  charter.md` from `$WORK`; it asserts exit 0 and counts one assertion through
  `tools/check-microformats.test.sh#say_ok` or `tools/check-microformats.test.sh#say_fail`. A copy that
  cannot be made fails the assertion naming the step. Observed by AC1 and AC2.
- **S2** — The arm discriminates on the stripped block. The same arm writes a second copy into the same
  prefix by one awk pass over the first copy: it holds every line of the first copy outside the span from
  `# >>> region_sh` to `# <<< region_sh`, and, where that span stood, markers included, only the line
  `. "$(dirname "$0")/lib/region.sh"`; the copy's file name holds no `region`. It runs that copy the
  same way and asserts, as one assertion through `say_ok` or `say_fail`, exit 2 together with an output line that holds `region` and
  does not hold `lib/region.sh`, so the source line's own `No such file or directory` line never meets it.
  The arm reads no message wording of the gate's: bash's command-not-found line for `region` meets it
  today, and `TOOL-dLinkedLibrary-65`'s refusal, which names `region_sh` and no library path, meets it once
  that unit lands, so the arm holds with or without it. No copy is staged by inserting a line after
  `set -u`. The arm's comment says what the assertion observes: the exit with a line only an absent
  reader prints, the source line's error excluded. Observed by AC1 and AC2.
- **S3** — The floor. `FLOOR_ASSERTIONS` (20 at HEAD `6fadfdf42`, PINNED,
  `tools/check-microformats.test.sh@7a61e363:228`) rises by the arm's two assertions. Observed by AC2.

## 3. Non-goals (OUT)

- The gate's own guard and its refusal message when its inline reader is absent:
  `TOOL-dLinkedLibrary-65`, its own unit; S2's assertion is independent of it.
- The gate's inline `region_sh` block: unit 43's, unchanged here.
- A class check over every shipped file that sources `lib/`: the `install-prefix (shipped surface)` leg's
  rule 3 already reads a kit segment under a derived base, and widening it is not this unit's.
- The suite's existing arms and their fixture: unchanged.

### Edges

- **hands-off** `TOOL-dLinkedLibrary-66` — nothing left: its S1 to S3, the stripped-block copy, its exit-2 assertion and its independence from unit 65's wording, are folded into this unit's S2 and AC1 at rev-3, so the main loop retires unit 66 as superseded (id 33 of the spec audit of units 54 to 64)
- **hands-off** `TOOL-dLinkedLibrary-74` — nothing for its S1: AC1 is the stripped-block form at rev-3, so no AMENDED answer naming unit 66 is owed in this unit's ledger, and unit 74's revision drops S1 (id 1 of the spec audit of units 54 to 64)

## 4. Design

### Evidence

- `tools/check-microformats.test.sh@7a61e363:64` finds the gate beside the suite, so at every prefix the
  arm copies the gate the install received.
- `tools/check-microformats.test.sh@7a61e363:65` makes the suite's `mktemp -d` scratch and removes it by
  its trap; `tools/check-microformats.test.sh@7a61e363:75-78` builds the one scratch repository every
  arm reuses, and `tools/check-microformats.test.sh#fixture` writes a charter the gate passes.
- `tools/govkit/entries/check-microformats.kit.toml@8863a649:26-29` ships the suite beside the gate, so
  the arm runs in every adopter that holds the gate.
- `tools/check-microformats.sh@6062a55e:27` is `set -u`, and the gate sets no `errexit` anywhere. Its
  inline block (`tools/check-microformats.sh#region`, markers at `tools/check-microformats.sh@6062a55e:271-287`)
  defines `region`, and the read at `tools/check-microformats.sh@6062a55e:327-330` exits 2 when `region`
  fails.
- Measured at HEAD `6fadfdf42` by a scratch probe: the copy alone exits 0; rev-2's copy with the source
  line inserted after `set -u` exits 0, since bash's `.` on a missing file returns 1, the script carries
  on and the inline block still defines `region` (the build pass's DIVERGENCE); the stripped copy exits 2,
  printing the source line's `lib/region.sh: No such file or directory` line, then
  `region: command not found`; the same stripped copy beside HEAD's `tools/lib/region.sh` placed at
  `pfx/kits/lib/region.sh` exits 0.
- The region census reads S2's strip line: `tools/lib/region.py#SHELL_SITE_RE` matches an awk pattern
  spelling `^# >>> `, and `tools/lib/region.py#check_exclusion` takes it as X6, a parity-block read,
  because `region_sh` is a `PARITY_ROWS` stem (`tools/lib/resolve-python.test.sh@7b6b9fd4:464`); the
  tree-wide census arm (`tools/lib/resolve-python.test.sh@7b6b9fd4:2342-2345`) still reads no site.

### Why a copy alone

The gate resolves its repository with `git rev-parse --show-toplevel`
(`tools/check-microformats.sh@6062a55e:289`) and runs from it, so a copy beside no `lib/` is the adopter's
shape: the install holds the gate and its suite, and nothing else from gov's tool root.

### Why the stripped block discriminates

A copy that still finds a library directory sources `region.sh`, defines `region` and exits 0, so S2's
assertion reds when the arm's copy step stops isolating the gate. A copy at a prefix with no library
directory has no `region` and exits 2. An inserted source line cannot tell the two apart, because the
inline block defines `region` either way.

### Rollout

The arm reads `tools/check-microformats.sh` when the suite runs. The gate it copies is the one unit 43
left, carrying `region_sh` inline, so both assertions are green at this pass's tip; a later edit that
replaces the block with a source of `lib/region.sh` reds S1's assertion, which is the arm doing its work.
No sibling orders before this unit.

### Files touched (estimate)

- `tools/check-microformats.test.sh`: S1 to S3

### Alternatives rejected

- **A line on 43's §7 naming the foreign-prefix leg.** That leg runs every self-test at three prefixes
  with gov's whole tool root present, `lib/` included, so naming it observes nothing new.
- **Asserting the gate's text carries no `lib/`.** A grep passes a gate that reads a sibling file by a
  name built at run time; running the copy observes the behaviour.
- **Inserting the source line after `set -u` (rev-2's S2).** It exits 0 on a correct gate, as measured
  above, so the arm reds a gate that does nothing wrong.
- **Turning on `errexit` in the gate so an inserted line fails.** It changes the shipped gate's exit table
  to rescue a fixture.

## 5. Production-readiness checklist

- security — the arm writes under the suite's own `mktemp -d` scratch, removed by its trap.
- perf / scale — one copy, one awk pass and two gate runs over the fixture already written.
- error / empty / loading states — a copy that cannot be made fails the arm naming the step; an awk pass
  that leaves the block in place makes the stripped copy exit 0, and the arm reds naming the exit it saw.
- observability — the arm prints `arm ok` or `arm FAIL` with the exit and output it saw, as every arm does.
- risks — none of order: units 54 and 56 are retired, and the gate the arm copies is green at the pass
  tip; unit 65 changes the stripped copy's message, which S2 does not read.
- testing — AC1 and AC2 by probe; the arm itself is the close's.
- migration — none.
- user docs — none under `help/`: the suite's header names its arms.

## 6. Acceptance criteria

- **AC1** — When the arm's runs are reproduced by hand in a scratch git repository under `%TEMP%/mf55`
  holding the suite's passing fixture as `charter.md`, with the gate's bytes at this pass's tip
  (`git show` of `tools/check-microformats.sh` at HEAD) copied alone into the prefix `pfx/kits` and `bash` running
  each copy from the repository's root with `charter.md` as its one argument: the copy alone exits 0; a
  second copy with every line from `# >>> region_sh` to `# <<< region_sh` replaced by
  `. "$(dirname "$0")/lib/region.sh"` exits 2 and prints a line holding `region` that is not the source
  line's own `No such file or directory` line; and that stripped copy, with the tip's
  `tools/lib/region.sh` placed in the prefix's library directory `pfx/kits/lib`, exits 0.
  Red when: the stripped copy exits 0 at a lib-less prefix, exits 2 with no `region` line beside the
  source line's own error, or does not exit 0 beside a library directory.
- **AC2** — When `grep -n "pfx/kits" tools/check-microformats.test.sh`,
  `grep -n "# >>> region_sh" tools/check-microformats.test.sh`, `grep -c "set -u"
  tools/check-microformats.test.sh` and `grep -n "^FLOOR_ASSERTIONS=" tools/check-microformats.test.sh` run
  at this pass's tip, the first prints the arm's copy line, the second the strip step, the third 1, the
  suite's own `set -u`, and the fourth the raised floor.
  Red when: the arm is absent, a copy is staged by a line keyed on `set -u`, or the floor does not count
  the arm's two assertions.
  figure: DERIVED at the pass, the floor at the pass's start plus 2; the `set -u` count PINNED at 1 at HEAD
  `6fadfdf42`.

## 7. Gates

`micro-format gate selftest` · `micro-format definitions` · `foreign-prefix parity (every self-test at three prefixes)` · `python resolver (behaviour + inline parity + idiom ban)` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/check-microformats.test.sh · covers AC1 AC2 · the gate copied alone to a lib-less prefix, the failing case staged by a copy whose region_sh block is replaced by a source of lib/region.sh, red at exit 0 beside a lib/region.sh · FLOOR_ASSERTIONS raised by 2

The `python resolver (behaviour + inline parity + idiom ban)` leg runs the tree-wide region census, which
reads S2's strip line.

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 18 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none
- **F2 — What does S2's assertion read beside exit 2?** Options: (a) the output names `region`, as unit 66
  S2 wrote it; (b) a line holding `region: command not found` or unit 65's `region_sh block is absent`,
  as unit 80 S21 corrects it; (c) a line holding `region` and not `lib/region.sh`. (a) is always met by
  the source line's own error line, the spec audit of units 65 to 74's M15 and L1 (ids 13 and 6,
  `2026-10-27-review-TOOL-dLinkedLibrary-65-spec-audit`), so it checks nothing beyond the exit; (b) reads
  unit 65's wording, which unit 66's S3 forbids; (c) excludes the source line, reads no gate wording and
  holds with or without unit 65. RESOLVED (agent, 2026-12-05, delegated): (c), under
  `doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`,
  rung 2, the record's own judged-sound alternative. Unit 80's S21, S22 and S25 (ids 13, 23 and 6) are
  met here, its S22 by AC2's `set -u` count; unit 80's revision drops them. options: (c) > (b) > (a) · pick: (c) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 37 to 53, id 12 (HIGH, item
  H1).
- rev-2 · 2026-10-27 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-66, TOOL-dLinkedLibrary-74, promoted from the spec audit of units 54 to 64; nothing else moved.
- rev-3 · 2026-12-05 · §1 to §10 · revised by `2026-12-05-prompt-TOOL-dLinkedLibrary-55-revision-brief`
  after the build pass's DIVERGENCE, rev-2's inserted-line copy exiting 0 at HEAD `6fadfdf42`. R1: unit
  66's S1 to S3 folded into S2 and AC1, the hand-off to unit 66 folded here and nothing left to it. R2:
  §3's Edges says unit 74's S1 has nothing to amend. R3: §1, §3, §4 Rollout and §5's risk line restated
  against retired units 54 and 56, the arm green at the pass tip on the gate unit 43 left. R4: every bare
  line citation re-cited as `path#symbol` or blob-pinned, AC1 reads the gate at HEAD, and §7 gains
  `python resolver (behaviour + inline parity + idiom ban)` for the census over S2's strip line. F2
  resolved.

## 10. Reuse audit

The seam extended is the suite's own harness, `tools/check-microformats.test.sh#say_ok`,
`tools/check-microformats.test.sh#say_fail` and `tools/check-microformats.test.sh#fixture`, with its one
reused scratch repository (`tools/check-microformats.test.sh@7a61e363:75-78`); the arm adds runs, not a
harness. The factory's `splice` in the `region_sh` block (`tools/lib/region.sh`) replaces a marker region
with a payload, but the suite carries no copy of that block, and inlining one under a parity row for a
single awk pass is a layer this arm does not use. `python tools/codebase-map/reuse_lookup.py "replace a
marker region of a file with a payload line, the lines between the markers dropped"` ranked
`write_fixture_files`, `region`, `unfenced_lines` and `write_file`, none a lib-less install probe, so no
existing seam fits beyond the suite being extended.

Recall terms used: `python tools/memory-recall/query.py "how does a suite stage a gate whose inline block is stripped at a lib-less prefix" --terms "stripped block lib-less prefix staged break region_sh inline copy splice"`
