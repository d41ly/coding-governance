# TOOL-dWellOiledMachine-110 — spec 108 gains AC22, which reads the S12 and S13 edits in spec 97 that no criterion observed

**Status:** CLOSED · rev-4 · 2026-12-18 · node a · Tier-2 · base 0689e7fa · streams tooling · order 71 · advances TOOL-dWellOiledMachine-62

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 |
| [2026-10-27-build-TOOL-dWellOiledMachine-110-deviation-1101.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-110-deviation-1101.md) | deviation | — |
| [2026-12-06-build-TOOL-dWellOiledMachine-110-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-110-acceptance-ledger.md) | journal | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-110-deviation-1551.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-110-deviation-1551.md) | deviation | — |
| [2026-10-27-review-TOOL-dWellOiledMachine-109-spec-audit.md](../reviews/2026-10-27-review-TOOL-dWellOiledMachine-109-spec-audit.md) | spec-audit | TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-115 |
| [2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md) | diff-review | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 TOOL-dWellOiledMachine-975 TOOL-dWellOiledMachine-976 TOOL-dWellOiledMachine-977 TOOL-dWellOiledMachine-978 TOOL-dWellOiledMachine-979 TOOL-dWellOiledMachine-980 TOOL-dWellOiledMachine-981 TOOL-dWellOiledMachine-982 TOOL-dWellOiledMachine-984 TOOL-dWellOiledMachine-990 TOOL-dWellOiledMachine-991 TOOL-dWellOiledMachine-992 TOOL-dWellOiledMachine-993 |

<!-- /gen:spec-records -->

## 1. Goal

Promoted from the spec audit of the round-5 promotions
(`memory/builds/dWellOiledMachine/reviews/2026-10-27-review-TOOL-dWellOiledMachine-98-spec-audit.md`),
finding 4, item H1, at HIGH. Item H1 carries finding 4 alone. Its bare-name half is finding 27's
defect, closed by TOOL-dWellOiledMachine-109.

Finding 4's own half is what AC12 never reads. 108 S12 rewrites 97 AC1's third clause, and 108 S13
adds a clause to 97 AC1 and a line to 97 §4 Evidence. AC12 reads only spec 90, so the edits to spec
97 could be skipped and AC12 would still certify them. This unit adds a criterion to spec 108 that
reads those edits in spec 97, and gives S13's §4 line an exact spelling so that criterion can find
it.

## 2. Scope (IN)

- **S1** — 108 S13 spells its line. Spec 108 takes a rev bump, its §9 line naming this unit and
  finding 4, whose S13 has 97's §4 Evidence gain the sentence "The flattened AC20 slice of spec 90,
  piped to `grep -c 'tools/memory-tree/door_fixture.py'`, printed 0 on spec 90 as committed at
  05ab0d1f8, before 97 S1's rewrite." Observed by AC1, AC2.
- **S2** — 108 gains AC22. The same rev bump adds to spec 108's §6, after AC21: "**AC22** — When
  `<AC1 of spec 97>` is piped to `grep -cF "tr '\n' ' '"` and to
  `grep -c "grep -c 'tools/memory-tree/door_fixture.py'"`, each prints 1, and
  `awk '/^## 4\./{p=1;next} /^## 5\./{p=0} p' <spec 97> | tr -s '\n ' ' ' | grep -c "printed 0 on spec 90 as committed at 05ab0d1f8"`
  prints 1. Red when: S12's slice or S13's base line is missing from spec 97." Observed by AC1, AC2.
- **S3** — The joins. The same rev bump has 108 S12 read "Observed by AC12, AC22" and 108 S13 read
  "Observed by AC12, AC22". Observed by AC1.
- **S4** — The route. The rev bump is made at BUILD-METHOD M2's cross-read, before the first code
  pass, in a spec pass whose commit touches spec 108 and whose subject names this unit and not
  TOOL-dWellOiledMachine-92. It lands before the amendments spec 108 makes are applied, so S1's
  sentence is what reaches spec 97. At this unit's own pass, at order 71, nothing is written: the
  pass runs AC1 to AC3 and records them. Observed by AC3.

## 3. Non-goals (OUT)

- AC12's bare-name greps over spec 90: finding 27, TOOL-dWellOiledMachine-109.
- S11's edits to spec 93 and their criterion: finding 32, TOOL-dWellOiledMachine-115.
- No "Observed by" parity check over every S-item. That is the report's left-shift line, a separate
  mechanism (M2).

### Edges

- **consumes-from** `TOOL-dWellOiledMachine-108` — S12, S13 and §6, which gain the joins, the exact §4 line and AC22 before unit 108's pass
- **consumes-from** `TOOL-dWellOiledMachine-98` — the ordering predicate, loaded from spec 98, that AC3 called until §8 F1 retired the call as moot
- **hands-off** `TOOL-dWellOiledMachine-112` — AC22, which 112 counts when it sets 108's criterion range to AC1 to AC23
- **hands-off** `TOOL-dWellOiledMachine-121` — S2's AC22 text and §4 Evidence, whose first count keys on `tr '\n' ' '` and whose §4 clause is flattened before its count (round-6 promotions audit, findings 5 and 20)

## 4. Design

### Evidence

- Re-run 2026-10-27 at HEAD 05ab0d1f8, 97's AC1 bullet, flattened, piped to `grep -c` prints 0 for
  `AC20`, 0 for `tools/runtime/supervise.py`, 0 for `tools/memory-tree/door_fixture.py` and 0 for
  `error-unmatch`. 97's §4 holds one line naming `door_fixture.py` and none reading "printed 0".
- 108 AC12 pipes only `<spec 90>`, and 108 S13 says "Observed by AC12" (finding 4's appendix row).
- After 108 S8, 97 AC1 spells both full paths in its `git ls-files --error-unmatch` clause as well,
  so a full-path count over 97 AC1 cannot tell S12's clause from S8's. 108 S10 also names `AC20` in
  97 AC1, since 97 AC1 runs 90 AC20's walk, so an `AC20` count cannot tell S12 apart; `tr '\n' ' '`
  and the quoted `grep -c 'tools/memory-tree/door_fixture.py'` occur in 97 AC1 only through S12.

### Files touched (estimate)

- `memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-108.md` (the rev bump)
- `memory/builds/dWellOiledMachine/README.md` (re-rendered by
  `python tools/memory-tree/gen_build_index.py --write`, since 108's rev cell moves)

### Alternatives rejected

- **Widen AC12 to read spec 97 too.** AC12 then observes two specs, and TOOL-dWellOiledMachine-109
  rewrites the same bullet at the same cross-read.
- **Grep 97 §4 for `door_fixture.py`.** It already counts 1 at base.

## 5. Production-readiness checklist

- security — N/A — spec text changes.
- perf / scale — N/A — three greps.
- error / empty / loading states — an absent §4 line or AC1 clause prints 0 and reads red.
- observability — AC22 names the two places it reads.
- risks — none beyond 108's own.
- testing — AC1 to AC3.
- migration — none.
- user docs — none: no verb or key a user types changes.

## 6. Acceptance criteria

`<spec N>` is `memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-N.md`, and
`<X of N>` is the bullet labelled X of spec N, from its label to the next column-0 `- **` label or
heading, flattened with `tr -s '\n ' ' '`. Each command runs from the repository root; the predicate
is loaded as TOOL-dWellOiledMachine-98 §6 states.

- **AC1** — When `<AC22 of 108>` is piped to `grep -c "AC1 of spec 97"` and to
  `grep -c "printed 0 on spec 90 as committed at 05ab0d1f8"`, each prints 1; `<S13 of 108>` piped to
  the second pattern prints 1; and `<S12 of 108>` and `<S13 of 108>` piped to `grep -c "AC22"` each
  print 1.
  Red when: spec 108 has no criterion reading spec 97, or S13's line has no exact spelling.
- **AC2** — When AC22's three counts run over `git show 05ab0d1f8:<spec 97>`, they print 0, 0 and 0;
  and when they run over `<spec 97>` at this unit's pass, after spec 108's amendments of spec 97 have
  landed, they print 1, 1 and 1.
  Red when: AC22 reads green on spec 97 before S12 and S13 were applied.
- **AC3** — When `grep -c '^\*\*Status:\*\* WONTDO' <spec 92>` runs, it prints 1.
  Red when: unit 92 is no longer WONTDO, so the order of this unit's rev bump of spec 108 against
  unit 92's build commit, which §8 F1 retired as moot, matters again.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `recall floor` · `recall floor arms` · `tier2-review self-test` · `policy fixtures`

No arm is added or moved: each criterion is a grep or a history probe at this unit's pass.

## 8. Open questions

- **F1 — How is AC3 settled, whose built unit 92 is WONTDO?** AC3 ran `check_amended_before_built
  108 110 92`. Unit 92 is the earliest build spec 108's corrections reach, and unit 92 is WONTDO,
  retired as moot by RUN.md's rescope entry of 2026-12-13T08:29:02Z (TOOL-dPlacedRequest-24 landed
  the one `write_dir_lock` factory, so no second definition exists for its ask row to warn about),
  and it has no build commit, so the call can never hold. (a) retire the call as moot, keeping AC3
  as the observation that unit 92 stays WONTDO, which turns red if the order matters again; (b) keep
  the call, which can never hold; (c) delete AC3. RESOLVED (agent, 2026-12-17, delegated): (a).
  options: (a) > (c) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of the round-5 promotions, finding
  4 (H1).
- rev-2 · 2026-10-27 · §3 · Edges: the reciprocal of each edge the spec audit of the round-6
  promotions' promoted units declare on this unit, mirrored from TOOL-dWellOiledMachine-121.
- rev-3 · 2026-12-17 · S2, §4 · the amendment tree's wave 2 spec pass applies
  TOOL-dWellOiledMachine-121 S11 and S17 (round-6 promotions audit, findings 5 and 20): AC22's
  first count reads `tr '\n' ' '`, a token only 108 S12 writes into 97 AC1, in place of `AC20`, and
  its §4 clause is flattened before its count; §4 Evidence's third bullet says 108 S10 also names
  `AC20` in 97 AC1. No M3 fold: each item's text matched rev-2.
- rev-4 · 2026-12-17 · AC3, §3, §8, §10 · the amendment tree's wave 5a settles each ordering criterion
  whose built unit is WONTDO: AC3's call against unit 92's build commit can never hold, so by F1 it
  is retired as moot and AC3 observes that unit 92 stays WONTDO; the Edges line to
  TOOL-dWellOiledMachine-98 and §10 name spec 98, where the predicate lives
  (2026-12-17-prompt-TOOL-dWellOiledMachine-98-ordering-brief).

## 10. Reuse audit

The seams reused are spec 108's own `<X of spec N>` slice and its §6 numbering, extended by one
criterion, and TOOL-dWellOiledMachine-98's predicate over `build_commit`
(`tools/unattended/lib-unattended.sh:1186`), loaded from spec 98 rather than copied. No new probe is
minted. The recall query below ranked this finding's own report and TOOL-aHonedRuleset-12, the open
ask for criteria greps run at base, among its first hits.

Probe: `python tools/codebase-map/reuse_lookup.py "slice one section of a spec and count a token in it"` returned
lexical neighbours only (`counts` and `slice` in two suites, `read_spec_revisions` in `design_lib.py`);
none slices a spec section for a criterion, so no existing seam fits beyond the idiom named above.

Recall terms used: `python tools/memory-recall/query.py "how is a promoted spec criterion that is
green before its build made red at base" --terms "criterion green at base bare name full path grep
count flattened slice red case rewrite"`
