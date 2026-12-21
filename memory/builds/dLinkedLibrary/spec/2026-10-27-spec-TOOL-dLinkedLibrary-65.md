# TOOL-dLinkedLibrary-65 — the micro-format gate refuses by name when its inline region reader is absent

**Status:** CLOSED · rev-2 · 2026-12-05 · node d · Tier-2 · base 5fede642 · streams tooling · order 5 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-65-deviation-651.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-65-deviation-651.md) | deviation | — |
| [2026-12-05-build-TOOL-dLinkedLibrary-65-acceptance-ledger.md](../build/2026-12-05-build-TOOL-dLinkedLibrary-65-acceptance-ledger.md) | journal | — |
| [2026-12-05-build-TOOL-dLinkedLibrary-65-widen-3.md](../build/2026-12-05-build-TOOL-dLinkedLibrary-65-widen-3.md) | widen | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-112 TOOL-dLinkedLibrary-113 TOOL-dLinkedLibrary-114 TOOL-dLinkedLibrary-115 TOOL-dLinkedLibrary-116 TOOL-dLinkedLibrary-117 |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-65-1-prompt-writer.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-65-1-prompt-writer.md) | log | — |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-65-2-spec-writer.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-65-2-spec-writer.md) | log | — |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-65-build-brief.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-65-build-brief.md) | journal | — |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-65-revision-brief.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-65-revision-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-65-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-65-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-74 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 54 to 64
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-54-spec-audit.md`) confirmed
finding **id 24 at HIGH**, report item **H1**. Id 33 shared the item as `TOOL-dLinkedLibrary-66`, which is
retired WONTDO and superseded by `TOOL-dLinkedLibrary-55` (`aa21f79cf`), CLOSED at `165108ea7`. Item M1
(ids 1 and 34) is the same defect at medium, batched in `TOOL-dLinkedLibrary-74`.

`TOOL-dLinkedLibrary-54`, the unit rev-1 repaired, is retired WONTDO (`e81f2014e`): its S1 to S4 were
built by `TOOL-dLinkedLibrary-43` (`3c727a05f`), whose S3 put the marker-region factory's `region_sh`
block inline in `tools/check-microformats.sh`, defining `tools/check-microformats.sh#region` and
`tools/check-microformats.sh#splice`. The defect id 24 named still holds in the gate unit 43 left. The
gate runs `set -u` with no `errexit` (`tools/check-microformats.sh@6062a55e:27`), and its read
`block=$(region "$FILE" "$OPEN" "$CLOSE") || { …; exit 2; }`
(`tools/check-microformats.sh@6062a55e:327-330`) never tests that `region` is defined. A copy whose
inline block is absent, a source of the library's `region.sh` standing in its place at a prefix holding
no library directory, reaches that read with `region` undefined: bash prints `region: command not
found`, and the gate exits 2 printing `check-microformats: the fence pair <!-- microformats --> /
<!-- /microformats --> in <file> is malformed: the closer precedes the opener, or a line begins with a
marker and is not it`, which names the wrong cause.

This unit has the gate test that its reader is defined before any other work, and refuse naming the
absent block, and adds the suite assertion that observes that refusal on unit 55's stripped-block copy.
It repairs the gate `TOOL-dLinkedLibrary-43` built, and builds after unit 55 (order 5).

## 2. Scope (IN)

- **S1** — The guard. The line directly below the gate's `# <<< region_sh` marker
  (`tools/check-microformats.sh@6062a55e:287`) is `declare -F region >/dev/null || { echo
  "check-microformats: the inline region_sh block is absent, so this gate has no region reader, and the
  gov library directory never ships with it"; exit 2; }`, so it runs before the `git rev-parse` line
  (`tools/check-microformats.sh@6062a55e:289`) and above the read. The line names no path under the
  library directory, and sits outside the block, whose bytes are unchanged. Observed by AC1 and AC2.
- **S2** — The staged break. The red case of the gate's isolation is unit 55's stripped copy: where the
  lines from `# >>> region_sh` to `# <<< region_sh` stood, markers included, it holds only the line
  `. "$(dirname "$0")/lib/region.sh"`. At a prefix holding no library directory that copy exits 2 printing
  S1's line; beside a copy of the canonical `region.sh` in that directory it exits 0. Observed by AC2.
- **S3** — The assertion. Inside the strip-success branch of unit 55's stripped-block arm in
  `tools/check-microformats.test.sh` (`tools/check-microformats.test.sh@3b23924b:239-251`), after that
  arm's own assertion, one more assertion through `tools/check-microformats.test.sh#say_ok` or
  `tools/check-microformats.test.sh#say_fail` reads the same run's `$rc` and `$out`: exit 2 together with
  an output line holding `region_sh block is absent`. Unit 55's assertion and its comment are unchanged.
  `FLOOR_ASSERTIONS` (`tools/check-microformats.test.sh@3b23924b:258`) rises by one. Observed by AC3.

## 3. Non-goals (OUT)

- Unit 55's assertion, which reads no wording of the gate's: unchanged. It holds with or without S1, so
  it is not this unit's observation (F2).
- Unit 54's acceptance ledger answer for its AC3: `TOOL-dLinkedLibrary-74`'s S2 (id 34). Unit 54 is
  retired WONTDO and holds no acceptance ledger; re-pointing that S2 is unit 74's own revision.
- `set -e`: unchanged. It would turn every unguarded failing command into an exit the gate's exit table
  (`tools/check-microformats.sh@6062a55e:26`) does not name.
- The `region_sh` block's body: `TOOL-dLinkedLibrary-43`'s (its S3), held byte-identical to
  `tools/lib/region.sh` by its parity row, and unchanged here.
- Any `KIT_*_VERSION` constant or `gov:kit` marker: the lander mints versions (`tools/push-main.sh`
  head comment, `TOOL-aMendedFleet-65`), and this gate carries no constant
  (`tools/govkit/entries/check-microformats.kit.toml` `version_from`).

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-54` — nothing it builds: unit 54 is retired WONTDO and its S1, the inline `region_sh` block S1 here guards, was built by unit 43; this line answers 54's standing hands-off (id 24)
- **hands-off** `TOOL-dLinkedLibrary-74` — the guard's `region_sh` line, which unit 74 records for unit 54's AC3 (id 34 of the spec audit of units 54 to 64)

## 4. Design

### Evidence

- `tools/check-microformats.sh@6062a55e:26-27`: "Exit 0 = every definition satisfies the grammar · 1 = an
  offender · 2 = could not run", then `set -u`; the file sets no `-e` and no `-o`.
- `tools/check-microformats.sh@6062a55e:268-287`: the `region_sh` block, credited to
  `TOOL-dLinkedLibrary-43` S3, defines two functions, `tools/check-microformats.sh#region` and
  `tools/check-microformats.sh#splice`; the gate calls only `region`, once, at
  `tools/check-microformats.sh@6062a55e:327`. So `declare -F region` answers exactly whether the block, or
  a source standing in for it, ran.
- `tools/check-microformats.sh@6062a55e:327-330`: the read and its refusal, the fence pair named
  malformed, the only exit-2 path a failing `region` reaches.
- `tools/check-microformats.test.sh@3b23924b:223-251`: unit 55's arm copies the gate alone into
  `$TMP/pfx/kits`, builds the stripped copy by one awk pass, and asserts exit 2 with an output line
  holding `region` and not `lib/region.sh`; bash's `region: command not found` meets it at HEAD, so the
  arm is green with or without S1.
- Measured at HEAD `c914825ae` by a scratch probe, the gate's tip copied alone to `gov/` of a scratch git
  repository holding the tip's `coding-governance-agents.template.md`: the copy as shipped exits 0; the
  stripped copy prints the source line's `gov/lib/region.sh: No such file or directory`, then
  `region: command not found`, then the fence-pair refusal, and exits 2; the stripped copy beside the
  tip's `tools/lib/region.sh` at `gov/lib/region.sh` exits 0.
- The idiom has a precedent: `tools/unattended/check-pass-order.sh@f6467549:341` refuses with exit 2 when
  `declare -F plan_state` finds no function after a slice.

### The read after S1

```bash
# <<< region_sh
declare -F region >/dev/null || { echo "check-microformats: the inline region_sh block is absent, so this gate has no region reader, and the gov library directory never ships with it"; exit 2; }

ROOT=$(git rev-parse --show-toplevel 2>/dev/null) || { echo "check-microformats: not a git tree"; exit 2; }
# … the subject, the fence counts …
block=$(region "$FILE" "$OPEN" "$CLOSE") || {
  echo "check-microformats: the fence pair $OPEN / $CLOSE in $FILE is malformed: the closer precedes the opener, or a line begins with a marker and is not it"
  exit 2
}
```

### Files touched (estimate)

- `tools/check-microformats.sh`: S1
- `tools/check-microformats.test.sh`: S3

### Alternatives rejected

- **`. "$(dirname "$0")/lib/region.sh" || exit 2` as the staged line.** It exits 2 too, but it names
  nothing and S2 would then stage a line the shipped gate must never hold.
- **Inserting the source line after `set -u` as the break.** It exits 0 on a correct gate, since the
  inline block still defines `region`, so the criterion is red on every correct build.
- **Widening unit 55's assertion to read S1's wording.** Its comment states it reads no gate wording, and
  a second assertion keeps that arm's claim true while observing S1.

## 5. Production-readiness checklist

- security — read-only gate; the guard runs before the repository is resolved or any line of the charter
  is graded.
- perf / scale — one builtin call.
- error / empty / loading states — an absent reader exits 2 naming the block, never a misleading pair
  message and never a clean set.
- observability — the refusal line names `region_sh`.
- risks — the guard reads only a function the block defines; the block's bytes, and so its parity row,
  are unchanged.
- testing — AC1 and AC2 by probe and a scratch install, AC3 by grep, and S3's assertion in the suite.
- migration — none: an adopter receives the guard on update.
- user docs — none under `help/`: the gate's header states its exits.

## 6. Acceptance criteria

- **AC1** — When `grep -n 'declare -F region' tools/check-microformats.sh`, `grep -n '^# <<< region_sh'
  tools/check-microformats.sh` and `grep -n '^block=$(region' tools/check-microformats.sh` run at this
  pass's tip, each prints one line, the guard's number one greater than the marker's and less than the
  read's.
  Red when: the guard is absent, sits above the block it tests, or sits below the read.
- **AC2** — When the gate at this pass's tip is copied alone to the prefix `gov` of a scratch git
  repository under `%TEMP%/mf65` holding the tip's `coding-governance-agents.template.md`, and `bash` runs
  that copy with no argument from the repository's root: the copy as shipped exits 0; S2's stripped copy
  exits 2 and prints `region_sh block is absent`; and the stripped copy with the tip's
  `tools/lib/region.sh` placed in the prefix's library directory exits 0.
  Red when: the stripped copy exits 0 at a lib-less prefix, or exits 2 printing no `region_sh` line.
- **AC3** — When `grep -c 'region_sh block is absent' tools/check-microformats.test.sh` and
  `grep -n '^FLOOR_ASSERTIONS=' tools/check-microformats.test.sh` run at this pass's tip, the first
  prints 1 and the second the raised floor.
  Red when: the assertion is absent, or the floor does not count it.
  figure: DERIVED at the pass, the floor at the pass's start plus 1; the count PINNED at 1, one assertion.

## 7. Gates

`micro-format definitions` · `micro-format gate selftest` · `govkit acceptance matrix` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/check-microformats.test.sh · covers AC2 AC3 · unit 55's stripped-block copy at a lib-less prefix, asserted to exit 2 printing `region_sh block is absent`, red at HEAD where it prints the fence-pair refusal · FLOOR_ASSERTIONS raised by 1

Re-joined against `tools/gate-legs.json`: `micro-format definitions` carries no guard and runs on every
bar; `micro-format gate selftest` guards both touched paths by name; `govkit acceptance matrix` guards
`tools/check-microformats.sh` by name. Every other guard either path trips is the broad `{prefix}/`
entry. `memory hygiene` and `spec tokens (a spec's own names resolve)` read this spec.

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 18 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none
- **F2 — Does unit 55's arm observe this unit's refusal, or is a new assertion owed?** H2 of the revision
  brief. Options: (a) one more assertion in the strip-success branch of unit 55's arm, reading the same
  run for `region_sh block is absent`, declared on a `New arm:` line; (b) no arm, AC2's scratch probe
  only. Unit 55's assertion admits bash's `region: command not found`, so it is green at HEAD and stays
  green if S1 is later deleted: it does not observe S1. (b) leaves the guard with no standing failing case,
  which the charter's `[gate]` rule refuses; (a) is red at HEAD and green at the tip. Unit 66's S3 forbade
  reading this unit's wording only so that its own arm held before this unit landed, and unit 66 is
  retired. Recommendation (a), under
  `doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`.
  RESOLVED (agent, 2026-12-05, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **Q1 — Does the hand-off to unit 74 still hold?** H2 of the revision brief. Answered: in this unit's
  half, yes. Unit 74 at rev-5 consumes the guard's `region_sh` line for its S2 (id 34), and S1 still
  prints it. Its S2 records it in unit 54's acceptance ledger, which a WONTDO unit never writes; where
  that answer lands is unit 74's own revision, a non-goal here.

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 54 to 64, id 24 (HIGH, item
  H1).
- rev-2 · 2026-12-05 · §1 · §2 S1 to S3 · §3 · §4 · §5 · §6 AC1 to AC3 · §7 · §8 F2, Q1 · §10 · re-grounded
  by `2026-12-05-prompt-TOOL-dLinkedLibrary-65-revision-brief`. H1: §1, S1, the block-body non-goal, the
  evidence and the read sketch restated against the `region_sh` block unit 43 built, defining `region`
  and `splice`, with the fence-pair refusal the read prints today; the guard placed directly below the
  block's close marker. H2: the consumes-from edge to retired unit 54 re-pointed at the block unit 43 built
  and kept only to answer 54's hands-off, the non-goal naming unit 66 dropped, §1 re-pointed at unit 43 and unit 55; unit 55's arm read and found green without S1, so S3,
  AC3 and the `New arm:` line add the assertion (F2); the hand-off to unit 74 answered (Q1). H3: every
  bare line citation re-cited blob-pinned or as `path#symbol`, the `check-unattended.sh` citation replaced
  by the gate's own block, §7's leg line re-joined against `tools/gate-legs.json`, and no version
  constant or `gov:kit` marker touched.

## 10. Reuse audit

The seam extended is the `region_sh` block unit 43 inlined (`tools/check-microformats.sh#region`) and the
gate's own exit-2 refusals (`tools/check-microformats.sh@6062a55e:289-330`); the guard adds one test of a
function the block defines, in the idiom `tools/unattended/check-pass-order.sh@f6467549:341` already uses.
S3 extends unit 55's arm and its harness, `tools/check-microformats.test.sh#say_ok` and
`tools/check-microformats.test.sh#say_fail`, reusing the arm's stripped copy and its run rather than
staging another. `python tools/codebase-map/reuse_lookup.py "refuse a micro-format gate whose inline
region reader is missing"` ranked `read_text`, `read`, `read_bytes` and `read_policy_value`, none a
definition guard, so no existing seam fits beyond the block, the gate and the suite.

Recall terms used: `python tools/memory-recall/query.py "how does a promoted high finding of a spec audit repair a unit at the next order step" --terms "spec-audit promoted high finding repairs order staged break conf reader row grammar census indirection"`
