# TOOL-dWellOiledMachine-104 — spec 96's ordering check is observed red: a fixture where unit 93's own pass touches spec 93 and no amendment precedes it

**Status:** CLOSED · rev-5 · 2026-12-18 · node a · Tier-2 · base 0689e7fa · streams tooling · order 68 · advances TOOL-dWellOiledMachine-62

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 |
| [2026-10-27-build-TOOL-dWellOiledMachine-104-deviation-1041.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-104-deviation-1041.md) | deviation | — |
| [2026-12-06-build-TOOL-dWellOiledMachine-104-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-104-acceptance-ledger.md) | journal | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-104-deviation-1545.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-104-deviation-1545.md) | deviation | — |
| [2026-12-17-prompt-TOOL-dWellOiledMachine-104-1-prompt-writer.md](../prompts/2026-12-17-prompt-TOOL-dWellOiledMachine-104-1-prompt-writer.md) | log | — |
| [2026-12-17-prompt-TOOL-dWellOiledMachine-104-2-spec-writer.md](../prompts/2026-12-17-prompt-TOOL-dWellOiledMachine-104-2-spec-writer.md) | log | — |
| [2026-12-17-prompt-TOOL-dWellOiledMachine-104-spec-pass-brief.md](../prompts/2026-12-17-prompt-TOOL-dWellOiledMachine-104-spec-pass-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dWellOiledMachine-98-spec-audit.md](../reviews/2026-10-27-review-TOOL-dWellOiledMachine-98-spec-audit.md) | spec-audit | TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 |
| [2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md) | diff-review | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 TOOL-dWellOiledMachine-975 TOOL-dWellOiledMachine-976 TOOL-dWellOiledMachine-977 TOOL-dWellOiledMachine-978 TOOL-dWellOiledMachine-979 TOOL-dWellOiledMachine-980 TOOL-dWellOiledMachine-981 TOOL-dWellOiledMachine-982 TOOL-dWellOiledMachine-984 TOOL-dWellOiledMachine-990 TOOL-dWellOiledMachine-991 TOOL-dWellOiledMachine-992 TOOL-dWellOiledMachine-993 |

<!-- /gen:spec-records -->

## 1. Goal

Promoted from the spec audit of the round-4 promotions
(`memory/builds/dWellOiledMachine/reviews/2026-10-27-review-TOOL-dWellOiledMachine-95-spec-audit.md`),
finding 30, item H1, at HIGH. Item H1 also carries findings 1, 11, 19, 29, 12, 20, 13, 21 and 31,
closed by TOOL-dWellOiledMachine-98 to -103 and -105 to -107. Finding 30 is the failure envelope of
96 AC5: its probe can never print the amendment, so it cannot tell whether the parse reached spec 93
before unit 93 built. Spec 93's history has its own trap for any replacement: unit 93's pass flips
spec 93's status, so the first commit touching spec 93 after the floor may be the pass itself. This
unit adds to spec 96 a criterion that runs TOOL-dWellOiledMachine-98's predicate on a scratch fixture
holding that trap, a prefix-matching id and both orders, so each red case is observed.

## 2. Scope (IN)

- **S1** — 96 gains its fixture. Spec 96 takes a rev bump, its §9 line naming this unit and finding
  30, whose §4 gains a `### Fixture` sub-head holding §4's script below, verbatim. Observed by AC1.
- **S2** — 96 gains AC8. The same rev bump adds to spec 96's §6: "**AC8** — When §4's fixture script
  runs from the repository root, it prints `pass-only 1`, `prefix 1`, `before 0` and `after 1`.
  fixture: a git repository in a fresh `abb96.XXXXXX` under `%TEMP%` directory, removed when the
  script exits. Red when: unit 93's own pass commit, or a commit naming `TOOL-dWellOiledMachine-960`, is read as the amendment, or an
  amendment after the pass reads as ordered." Observed by AC1, AC2.
  **Readers:** by name: `memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-96.md`, whose AC8 carries the fixture text. by value: NO VALUE READERS — the fixture directory is read only by its own script.
- **S3** — 96 §5's testing line reads "AC1 to AC8, and the arm S3 adds to spec 93's §7". Observed by
  AC1.
- **S4** — The route. The rev bump is made at BUILD-METHOD M2's cross-read, before the first code
  pass, in a spec pass whose commit touches spec 96 and whose subject names this unit and not
  TOOL-dWellOiledMachine-93. At this unit's own pass, at order 68, nothing is written: the pass runs
  AC1 to AC3 and records them. Observed by AC3.

## 3. Non-goals (OUT)

- The predicate: finding 1, TOOL-dWellOiledMachine-98. 96 AC5's text: finding 20,
  TOOL-dWellOiledMachine-103. 96 S4's join naming AC8: finding 12, TOOL-dWellOiledMachine-102.
- No suite arm: the fixture is a probe the criterion runs, not a merge-bar suite.

### Edges

- **consumes-from** `TOOL-dWellOiledMachine-96` — §4, §5's testing line and §6, which gain the fixture and AC8 before unit 96's pass
- **consumes-from** `TOOL-dWellOiledMachine-98` — the predicate the fixture loads from spec 98 and runs
- **hands-off** `TOOL-dWellOiledMachine-102` — AC8, which 96 S4's rewritten join names as an observer
- **hands-off** `TOOL-dWellOiledMachine-103` — the fixture line that shares the loader string 103 AC1 counts in spec 96
- **hands-off** `TOOL-dWellOiledMachine-115` — §3 Edges, §4's fixture, §5, §10 and the S2 and AC2 fixture texts, which gain the edge to unit 103, a per-run directory and `build_fixture` (round-5 promotions audit, findings 1, 18 and 31)

## 4. Design

### The fixture

The script below is what S1 places in spec 96's §4.

```bash
eval "$(sed -n '/^check_amended_before_built() {/,/^}/p' memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-98.md)"
export LIB="$PWD/tools/unattended/lib-unattended.sh"
fx=$(mktemp -d "$(cygpath -u "$TEMP")/abb96.XXXXXX"); trap 'cd /; rm -rf "$fx"' EXIT; git init -q "$fx"; cd "$fx" || exit 1
git config user.email fx@fx; git config user.name fx
s=memory/builds/dWellOiledMachine/spec; mkdir -p "$s"
c() { git add -A; git commit -qm "$1"; }
echo 1 > "$s/x-TOOL-dWellOiledMachine-93.md"; c "spec(dWellOiledMachine): TOOL-dWellOiledMachine-93"
echo 1 > "$s/x-TOOL-dWellOiledMachine-96.md"; c "spec(dWellOiledMachine): TOOL-dWellOiledMachine-96"; git tag floor
ps() { mkdir -p tools; echo "p$1" >> tools/x.py; echo "INPROGRESS $1" >> "$s/x-TOOL-dWellOiledMachine-93.md"; c "build(dWellOiledMachine): TOOL-dWellOiledMachine-93 built"; }
am() { printf '## 9.\n- a%s · %s\n' "$1" "$2" >> "$s/x-TOOL-dWellOiledMachine-93.md"; c "spec(dWellOiledMachine): $2 amends spec 93"; }
git checkout -q -B pass-only floor; ps 1; check_amended_before_built 93 96 93; echo "pass-only $?"
git checkout -q -B prefix floor; am 2 TOOL-dWellOiledMachine-960; ps 2; check_amended_before_built 93 96 93; echo "prefix $?"
git checkout -q -B before floor; am 3 TOOL-dWellOiledMachine-96; ps 3; check_amended_before_built 93 96 93; echo "before $?"
git checkout -q -B after floor; ps 4; am 4 TOOL-dWellOiledMachine-96; check_amended_before_built 93 96 93; echo "after $?"
cd - >/dev/null; rm -rf "$fx"; trap - EXIT
```

In `pass-only` the pass commit is the first commit after the floor touching spec 93, as unit 93's
status flip would be; a predicate reading "first commit touching the spec" would call it the
amendment. In `prefix` the only earlier commit touching spec 93 names a longer id. Each amendment
writes a §9 line naming the unit its second argument gives, the content the predicate reads
(TOOL-dWellOiledMachine-98 S4), so `prefix` stages that line naming `TOOL-dWellOiledMachine-960`.

### Evidence

- 96 AC5's probe printed e446e9582 over 0689e7fa..HEAD (finding 30's appendix row), and
  `grep -c derive_arm_suite_path` over spec 93 printed 0 there, which makes a content anchor work for
  this spec alone (finding 31 shows it fails for spec 91).
- These four cases, run 2026-10-27 with TOOL-dWellOiledMachine-98's function loaded from a scratch
  file, printed 1, 1, 0 and 1 in that order.
- Re-run 2026-12-17 at c5e8c0b12, with the predicate loaded from spec 98 at rev-7 and each
  amendment writing its §9 line, they printed `pass-only 1`, `prefix 1`, `before 0` and `after 1`.

### Files touched (estimate)

- `memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-96.md` (the rev bump)
- `memory/builds/dWellOiledMachine/README.md` (re-rendered by
  `python tools/memory-tree/gen_build_index.py --write`, since 96's rev cell moves)

### Alternatives rejected

- **Spec 95's fixture reused.** Its cases do not hold a pass commit that touches the amended spec
  with no amendment before it, the trap specific to spec 93.
- **A staged break in the live repository.** It writes commits into the run's own history.

## 5. Production-readiness checklist

- security — N/A — a scratch repository under `%TEMP%`, removed by the script.
- perf / scale — ten commits and four predicate calls.
- error / empty / loading states — `pass-only` is the empty amendment population.
- observability — the four printed lines.
- risks — `cygpath` is Git Bash's; the repository runs there. Each run makes its own directory, so two
  runs on one machine never share a repository.
- testing — AC1 to AC3.
- migration — none.
- user docs — none: no verb or key a user types changes.

## 6. Acceptance criteria

`<spec N>` is `memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-N.md`.
Each command runs from the repository root; the predicate is loaded as TOOL-dWellOiledMachine-98 §6
states.

- **AC1** — When `grep -c "^### Fixture"`, `grep -c "^- \*\*AC8\*\*"` and `grep -c "testing — AC1 to AC8"`
  run over `<spec 96>`, each prints 1.
  Red when: spec 96 carries no red case for its ordering criterion.
- **AC2** — When the script under spec 96's `### Fixture` runs, it prints `pass-only 1`, `prefix 1`,
  `before 0` and `after 1`.
  fixture: a git repository in a fresh `abb96.XXXXXX` under `%TEMP%` directory, removed when the
  script exits.
  Red when: a pass commit or a prefix-matching id is read as the amendment, or the late case exits 0.
- **AC3** — When `awk '/^## 9\./{p=1;next} /^## 10\./{p=0} p' <spec 96> | tr -s '\n ' ' '` is piped to
  `grep -c "TOOL-dWellOiledMachine-104 S1 to S3 (finding 30:"`, it prints 1.
  Red when: spec 96's revision log records no amendment by this unit, so the fixture AC1 and AC2
  read never landed by its route (§8 F2).

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `recall floor` · `recall floor arms` · `tier2-review self-test` · `policy fixtures`

No arm is added or moved: the fixture is a probe that 96 AC8 and this unit's AC2 run.

## 8. Open questions

- **F1 — Does AC2, whose fixture calls the predicate with built unit 93, stay?** Its unit 93 is a
  scratch commit in the fixture's own repository, not the CLOSED unit 93 built at 4ab47571e, so the
  order it reads is the one each case stages; the script prints `pass-only 1`, `prefix 1`,
  `before 0` and `after 1`, measured 2026-12-17 (§4 Evidence). AC2 runs spec 96's copy, which reads
  green once wave 5b re-copies this fixture into spec 96. (a) keep it; (b) rename the fixture's
  units. RESOLVED (agent, 2026-12-17, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F2 — How is AC3 settled, whose built unit 93 is CLOSED?** AC3 ran
  `check_amended_before_built 96 104 93`. This unit's rev bump of spec 96 landed at c5e8c0b12, the
  wave 4b pass, after unit 93's build commit 4ab47571e, so the call can only read red. The ordering
  was missed because the run built unit 93 before the amendment tree's spec passes ran, so M2's
  cross-read did not precede that code pass. The amendment adds spec 96's fixture, AC8 and testing
  line, spec text only: no code unit 93 built reads it. (a) rewrite AC3 as the observation that spec
  96's revision log records this unit's amendment; (b) keep the call; (c) delete AC3. RESOLVED
  (agent, 2026-12-17, delegated): (a).
  options: (a) > (c) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of the round-4 promotions, finding
  30 (H1).
- rev-2 · 2026-10-27 · §3 · Edges: the reciprocal of each edge the spec audit of the round-5
  promotions' promoted units declare on this unit, mirrored from TOOL-dWellOiledMachine-115.
- rev-3 · 2026-12-17 · S2, §3, §4, §5, AC2, §10 · the amendment tree's wave 3a spec pass applies
  TOOL-dWellOiledMachine-115 S1 (round-5 promotions audit, finding 1: Edges gains the hands-off line
  to unit 103, whose AC1 counts the loader string this fixture shares), S14 (finding 31: the fixture
  makes its own `mktemp -d` directory under `%TEMP%` and removes it on exit, S2's and AC2's fixture
  texts say so, and §5's risks line says each run makes its own directory) and S21 (finding 18: §10
  names `build_fixture` in `routed_commits.py` and why the fixture does not use it). M3 fold: S21's
  `tools/memory-tree/routed_commits.py@05ab0d1f8:387` held `build_fixture` at 05ab0d1f8 and holds
  other code at HEAD, so §10
  cites it as `#build_fixture` and pins the line to 05ab0d1f8. A second fold: S14's 'removed when the
  script exits' makes S2 retire a named thing, so S2 gains the **Readers:** clause 115 S14 carries for
  the same text, naming spec 96.
- rev-4 · 2026-12-17 · §3, §4, §10 · the amendment tree's wave 4a spec pass applies the supersession
  rule: TOOL-dWellOiledMachine-95 is CLOSED at d2c7b8609, so TOOL-dWellOiledMachine-98's predicate
  is never written into spec 95 and spec 98's §4 is its one home; every loader here reads it from
  spec 98's path in place of spec 95's (2026-12-17-prompt-TOOL-dWellOiledMachine-98-spec-pass-brief).
- rev-5 · 2026-12-17 · §4, AC3, §8 · the amendment tree's wave 5a settles the predicate's attribution
  fault for this fixture and each ordering criterion whose built unit is CLOSED: the fixture's
  amendment writes a §9 line naming its unit, the content spec 98's predicate now reads, and §4
  Evidence records the counts it prints; F1 keeps AC2, whose unit 93 is a scratch commit, and by F2
  AC3 reads the amendment recorded in spec 96's revision log
  (2026-12-17-prompt-TOOL-dWellOiledMachine-98-ordering-brief).

## 10. Reuse audit

The seam reused is TOOL-dWellOiledMachine-98's predicate, loaded from spec 98 exactly as the live
criteria load it. The probe `python tools/codebase-map/reuse_lookup.py "check that a spec amendment
commit landed before the unit's build commit"` ranked `build_fixture` as the house fixture builder.
The one that builds history is `tools/memory-tree/routed_commits.py#build_fixture`
(line 387 at 05ab0d1f8), which builds a scratch repository from an ordered commit list
in one `git fast-import`. It is not used: it is Python inside a kit self-test, and the fixture must
run the bash predicate between commits on several branches, so the script stays a probe. The recall query below ranked the round-4 report's "stage the
red case once" line first.

Recall terms used: `python tools/memory-recall/query.py "how do we check that an amendment of a spec
landed before the amended unit built" --terms "amendment ordering ancestor build commit pass order
merge-base is-ancestor first pass spec revision"`
