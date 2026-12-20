# TOOL-dWellOiledMachine-996 — four runtime suite legs guard their whole import closure

**Status:** CLOSED · rev-1 · 2026-12-19 · node a · Tier-2 · base 710b9f0c0 · streams tooling · order 89 · advances TOOL-dWellOiledMachine-62
**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-06-build-TOOL-dWellOiledMachine-996-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-996-acceptance-ledger.md) | journal | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-996-deviation-1633.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-996-deviation-1633.md) | deviation | — |
| [2026-12-19-prompt-TOOL-dWellOiledMachine-996-1-prompt-writer.md](../prompts/2026-12-19-prompt-TOOL-dWellOiledMachine-996-1-prompt-writer.md) | log | — |
| [2026-12-19-prompt-TOOL-dWellOiledMachine-996-2-spec-writer.md](../prompts/2026-12-19-prompt-TOOL-dWellOiledMachine-996-2-spec-writer.md) | log | — |
| [2026-12-19-prompt-TOOL-dWellOiledMachine-996-adopt-brief.md](../prompts/2026-12-19-prompt-TOOL-dWellOiledMachine-996-adopt-brief.md) | journal | — |
| [2026-12-19-review-TOOL-dWellOiledMachine-994-closing-diff-round2.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-994-closing-diff-round2.md) | diff-review | TOOL-dWellOiledMachine-994 TOOL-dWellOiledMachine-995 TOOL-dWellOiledMachine-997 TOOL-dWellOiledMachine-998 |

<!-- /gen:spec-records -->

## 1. Goal

The closing diff review's round 1 found item H3 (id 5): the legs 'runtime bindings fixtures',
'runtime session-binding fixtures', 'runtime workspace fixtures' and 'commit-keys selftest' each guard
a few files of a suite that imports far more. After an edit to a module only the closure reaches, a
scoped bar skips the leg and reuses its stale green. This unit widens each guard to cover its whole
import closure, so the 'python reads' leg's guard arm prints no gap for these four legs.

## 2. Scope (IN)

- **S1** — Each of the four `[[gate_leg]]` rows in `tools/runtime/kit.toml` gets a guard that covers
  its suite's import closure, by one rule:
  - every closure module under the runtime kit is named exactly, as `{kit}/<module>.py`, from the list
    `python tools/run-gates/py_reads.py --guards "<leg>"` prints at the time of the edit;
  - every sibling kit the closure reaches is named once, as its directory `{prefix}/<kit>/`;
  - every entry the walk cannot see stays where it is: `{kit}/bindings.sh` and `{kit}/session-binding.sh`,
    and, in the `[gate_leg.gov]` override, `skills/session-kickoff/manifest-check.sh` and `.githooks/`.

  The rows are at `tools/runtime/kit.toml@1bef317c46af:237` (bindings), `:256` and its override `:264`
  (session-binding), `:277` (workspace), and `:320` and its override `:336` (commit-keys). Where a
  row has a `[gate_leg.gov]` guard, that guard is the row's guard plus the gov-only entries, so the two
  lists change together. The sibling directories each leg gains, measured at base (PINNED 2026-12-19):

  | Leg | Sibling directories added |
  |---|---|
  | runtime bindings fixtures | none |
  | runtime session-binding fixtures | `{prefix}/loop/` `{prefix}/memory-recall/` `{prefix}/memory-tree/` `{prefix}/playbook/` `{prefix}/policy/` `{prefix}/roles/` `{prefix}/runlog/` `{prefix}/unattended/` |
  | runtime workspace fixtures | `{prefix}/loop/` `{prefix}/memory-recall/` `{prefix}/memory-tree/` `{prefix}/playbook/` `{prefix}/policy/` `{prefix}/roles/` `{prefix}/runlog/` |
  | commit-keys selftest | `{prefix}/lib/` `{prefix}/loop/` `{prefix}/memory-recall/` `{prefix}/memory-tree/` `{prefix}/playbook/` `{prefix}/policy/` `{prefix}/roles/` `{prefix}/runlog/` |

  Observed by AC1, AC2, AC3 and AC5.
- **S2** — `tools/gate-legs.json` is re-rendered by `python tools/run-gates/leg_factory.py --write`,
  never hand-edited (`tools/run-gates/README.md@3a75f58a27a0:1393`). The manifest is a watched path of
  `memory/guides/SESSION-KICKOFF.md` (`memory/guides/SESSION-KICKOFF.md@8cf19abedb69:7`), so the same
  commit re-stamps its `last-audit` line. Observed by AC4.

## 3. Non-goals (OUT)

- No edit to any CLOSED spec (P19), and no edit to `tools/run-gates/py_reads.py`: the guard arm
  already reds these gaps, and the class record names it as the gate.
- No change to the guards of 'runtime selftest' or 'process-monitor census selftest'. At base the
  guard arm also reds those two legs, 72 and 7 lines (PINNED 2026-12-19). The brief carries finding
  id 5 alone, so those gaps are handed off below.
- No change to any leg's argv, ceiling or chunk, and no new leg.
- No change to the closure walk's reach. The walk adds every directory a `resolve_kit_dir` literal
  names, so a closure holds modules a suite may never load. This unit guards the closure the gate
  computes; it does not narrow it.

### Edges

- **consumes-from** external — the four legs as units 39, 12, 11 and 33 landed them in `tools/runtime/kit.toml`, and the guard arm of `tools/run-gates/py_reads.py`, each at base 710b9f0c0
- **hands-off** external — the guard gaps of 'runtime selftest' (72 lines) and 'process-monitor census selftest' (7 lines), which keep the 'python reads' leg red after this unit, for the main loop to disposition at the close

## 4. Design

### Evidence

Probes run for this spec at base 710b9f0c0, 2026-12-19:

- `tools/run-gates/py_reads.py#derive_guard_gaps` walks each guarded leg whose argv runs a Python
  file. It counts a module as covered when a guard entry equals it, or ends `/` and prefixes it.
  `tools/run-gates/py_reads.py#run_both` exits 1 when any leg has a gap, and
  `tools/run-gates/py_reads.py#run_guards` prints one leg's closure and its gaps.
- `python tools/run-gates/py_reads.py --guards "<leg>"` exits 1 for each of the four legs. The
  closure and gap counts are (PINNED 2026-12-19):

  | Leg | Closure | Gaps | Runtime modules in the closure |
  |---|---|---|---|
  | runtime bindings fixtures | 10 | 9 | 10 |
  | runtime session-binding fixtures | 119 | 116 | 41 |
  | runtime workspace fixtures | 118 | 114 | 41 |
  | commit-keys selftest | 126 | 120 | 41 |

  The review counted the runtime modules alone. The full closures reach eight sibling kits through
  `resolve_kit_dir` literals, such as `policy` at `tools/runtime/act.py@0a58e53fdd50:286`, `loop` at
  `:298` and `memory-tree` at `:348`.
- Over all 36 walked legs, six have gaps at base: these four, 'runtime selftest' (72) and
  'process-monitor census selftest' (7) (PINNED 2026-12-19, by `derive_guard_gaps` over the manifest).
- The guards are declared in `tools/runtime/kit.toml`, with a `[gate_leg.gov]` override for
  session-binding and commit-keys, and the manifest is rendered from those rows
  (`tools/run-gates/README.md@3a75f58a27a0:1393`).
- `tools/check-spec-tokens.py#derive_guarded_legs` drops every guard carried by more than
  `BROAD_LEG_FLOOR` legs, which is 5 (`tools/check-spec-tokens.py@8a6f8b38a321:647`), from the guards
  join. At base, `{prefix}/runtime/` is carried by 2 legs ('runtime selftest', 'runtime points
  registry'). Each sibling directory in S1's table except `{prefix}/unattended/` is carried by 13 to
  36 legs, so it is already broad. `{prefix}/unattended/` is carried by none (PINNED 2026-12-19).
- The class record `memory/gotchas/held-suite-guard-misses-a-sibling-kit.md@28da59c48ac5` prefers
  exact files to a sibling's directory, because a directory "can tip a shared guard past
  `BROAD_LEG_FLOOR`". S1's sibling directories are already past it, so this reason does not apply to
  them.

### The guard rule, and what it keeps

A projection of S1's rule onto the manifest at base leaves 0 gaps for each of the four legs, with
11, 51, 49 and 51 entries in the gov rows. It makes no guard newly broad. No runtime module entry is
carried by more than 4 legs (PINNED 2026-12-19, a scratch projection through `derive_guard_gaps`).

The rule covers the closure the gate computes now. A runtime module the suite starts importing later
is a new gap, and the guard arm reds it. A module in a sibling kit the closure already reaches is
covered by that kit's directory. So are the data files the suites read there, such as
`tools/policy/catalogue.toml` and `tools/playbook/edges.toml`, which the arm lists as not read.

### Inventory

No identifier is minted. The unit edits values in existing rows.

### Files touched (estimate)

- S1: `tools/runtime/kit.toml`
- S2: `tools/gate-legs.json`, rendered by `leg_factory.py --write`, and `memory/guides/SESSION-KICKOFF.md`,
  the kickoff manifest that watches it, its `last-audit` line re-stamped in the same commit

### Alternatives rejected

- **`{kit}/` alone, the directory guard 'runtime selftest' uses.** This closes 'runtime bindings
  fixtures' only. The other three closures leave 77 to 85 sibling-kit gaps, so AC1 fails.
- **`{kit}/` together with S1's sibling directories.** This closes all four, but `{prefix}/runtime/`
  goes from 2 legs to 6, past the floor. The guards join would drop it, so a later spec that touches a
  runtime file would no longer owe 'runtime selftest' or these four legs. AC3 fails.
- **The `--guards` list verbatim, every module exact.** This closes all four, but it tips six sibling
  modules past the floor, among them `{prefix}/memory-tree/tree_lib.py` and
  `{prefix}/roles/roles_lib.py` (PINNED 2026-12-19). It also adds about 300 entries that change with
  every import, and it covers no data file. F1 ranks it second.

## 5. Production-readiness checklist

- security — N/A — the unit changes which edits run a leg. It adds no write path or surface.
- perf / scale — the four legs run on more edits: any change under a sibling kit S1 names now runs
  them, at ceilings of 180, 600, 180 and 300 s. A full bar runs them anyway. A scoped bar runs them
  more often, which is the point of the fix.
- error / empty / loading states — N/A — a guard is a list of pathspecs. An empty or absent list is
  out of scope, and every row keeps entries.
- observability — the 'python reads' leg prints one `RED guard` line for each remaining gap.
  `--guards "<leg>"` prints each leg's closure.
- risks — the runtime module lists go stale when imports change. The guard arm reds a new import. An
  import that goes away leaves a surplus entry, which nothing reds (§7).
- testing — the criteria in §6. No suite arm is added.
- migration — N/A — the leg rows change in place. No data moves.
- user docs — N/A — no page under `help/` names these guards
  (a `git grep` of the four leg names under `help/` prints nothing at base).

## 6. Acceptance criteria

- **AC1** — When `python tools/run-gates/py_reads.py --guards "<leg>"` runs for each of
  'runtime bindings fixtures', 'runtime session-binding fixtures', 'runtime workspace fixtures' and
  'commit-keys selftest', each run exits 0 and prints no `py-reads: RED guard` line.
  Red when: a guard still leaves out a walked module. At base the four runs exit 1 with 9, 116, 114
  and 120 such lines.
  figure: PINNED 2026-12-19 at base 710b9f0c0.
- **AC2** — When the 'python reads' leg's command `python tools/run-gates/py_reads.py` runs and its
  output goes through
  `grep -cE "^py-reads: RED guard · (runtime bindings fixtures|runtime session-binding fixtures|runtime workspace fixtures|commit-keys selftest) · "`,
  the count is 0.
  Red when: one of the four rows is not re-rendered into the manifest. At base the count is 359.
  The leg's exit status is not this criterion's observation, because the two legs §3 hands off keep it
  1.
  figure: PINNED 2026-12-19 at base 710b9f0c0.
  cost: one whole-tree read, under the leg's 120 s ceiling.
- **AC3** — When `python tools/check-spec-tokens.py --spec <this spec>` runs over this
  file, its `guards join` line, cut with `sed -e 's/.*legs): //' -e 's/ ([0-9]*)//g' | tr ' ' '\n' | sort`,
  prints the same 13 names it prints at base: `.githooks/`, `tools/`, `tools/lib/`, `tools/loop/`,
  `tools/memory-recall/`, `tools/memory-tree/`, `tools/playbook/`, `tools/policy/`, `tools/roles/`,
  `tools/run-gates/`, `tools/runlog/`, `tools/workflows/replay_scorer.py` and
  `tools/workflows/review_replay.py`.
  Red when: the widening pushes a guard past `BROAD_LEG_FLOOR`, such as `tools/runtime/` under a
  `{kit}/` guard, or `tools/memory-tree/tree_lib.py` under the verbatim list.
  figure: PINNED 2026-12-19 at base 710b9f0c0. A later unit that changes another leg's guard moves it.
- **AC4** — When `python tools/run-gates/leg_factory.py --check` runs, it exits 0 and prints a
  `fresh` line.
  Red when: `tools/gate-legs.json` is edited by hand, or `tools/runtime/kit.toml` changes and the
  manifest is not re-rendered.
- **AC5** — When
  `python -c "import json,sys; r={l['name']: l['guard'] for l in json.load(open(sys.argv[1], encoding='utf-8'))}; print(any('manifest-check.sh' in g for g in r['runtime session-binding fixtures']), '.githooks/' in r['commit-keys selftest'], any(g.endswith('bindings.sh') for g in r['runtime workspace fixtures']))" tools/gate-legs.json`
  runs, it prints `True True True`.
  Red when: the guard rewritten from the `--guards` list drops a non-Python entry the walk cannot see.

## 7. Gates

`python reads (a name never bound, an import outside its guard)` · `gate-leg conformance` · `govkit selfcheck` · `runtime selftest` · `runtime points registry` · `run-gates gov canary` · `run-gates canary` · `measure-legs selftest` · `policy fixtures` · `recall floor` · `recall floor arms` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

The bar's 'python reads' leg stays red after this unit because of the two legs §3 hands off. At the
close it is observed by AC2's count, not by its exit status.

What these gates do not check: the guard arm reds a missing entry, but not a surplus one, so a module
the closure stops reaching stays guarded and nothing says so. It does not walk the adopter form of the
two rows with a `[gate_leg.gov]` override, because `py_reads.py` is gov-only. It does not see a module
reached through a subprocess, a `python -c` body or a computed kit name. AC3 grades breadth against
today's manifest only.

## 8. Open questions

- **F1 — Which guard form covers each closure (S1)?** The review offered the directory guard
  `{prefix}/runtime/`, as 'runtime selftest' uses, or the list `py_reads.py --guards` prints. Neither
  passes as written (§4 Alternatives rejected).
  (a) The runtime kit's closure modules exact, plus one directory for each sibling kit the closure
  reaches, which is already broad except `{prefix}/unattended/`. It closes all four legs, tips no guard
  past the floor, and covers the sibling kits' data files and any later import inside those kits.
  (b) The `--guards` list verbatim. It closes all four legs, but it tips six sibling modules past the
  floor, adds about 300 entries, and covers no data file.
  (c) `{kit}/` with the sibling directories. It closes all four legs, but it tips `{prefix}/runtime/`
  past the floor and fails AC3. Veto 1 discards it.
  (d) `{kit}/` alone. It closes one leg and fails AC1. Veto 1 discards it.
  Recommendation: (a). It satisfies every criterion, leaves the fewest follow-ups, and extends the
  row shape the runtime kit's descriptors already use.
  RESOLVED (agent, 2026-12-19, delegated): (a), under the run's M3 mandate.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **FACT-QUESTION · F2 — Why did the red 'python reads' leg not stop these four legs landing?** A
  pass runs no merge bar, and the bar runs once, after the last unit is terminal
  (`memory/guides/BUILD-METHOD.md@e324258a3459:200`, `:205`). After each pass commit the main loop runs
  only the pass legs. The 'python reads' row carries no `pass_leg` field
  (`tools/gate-legs.json@fca1607a4441:5598`), so no pass ran it, and it carries no `precommit` argv, so
  no commit ran it. The legs came in with units 39, 12, 11 and 33, and the first bar to read them is the
  close's. The close's bar is therefore the observation, through AC2.
  (a) The guard arm never ran between those passes and the close: no pass leg, no pre-commit argv,
  and one bar at the close.
  RESOLVED (agent, 2026-12-19, delegated): (a), by the probes cited above.
  options: (a) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-19 · initial draft, by the brief 2026-12-19-prompt-TOOL-dWellOiledMachine-996-adopt-brief:
  the closing diff review's item H3 (id 5) as S1 and S2, the guard form as §8 F1, and why the leg's red
  did not stop the landing as §8 F2, each read at base 710b9f0c0.

## 10. Reuse audit

The source is the review record `2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1`,
item H3 (id 5), its Fix and Left-shift paragraphs.

The seams extended: the four `[[gate_leg]]` rows and their `[gate_leg.gov]` overrides in
`tools/runtime/kit.toml`, rendered by `tools/run-gates/leg_factory.py --write`. The derivation is
`tools/run-gates/py_reads.py#run_guards`, the list the guard arm already computes. The breadth
predicate is `tools/check-spec-tokens.py#derive_guarded_legs`. The precedent is
`TOOL-dLandedOwners-6`, which closed the 'policy fixtures' guard against its closure under the class
record `memory/gotchas/held-suite-guard-misses-a-sibling-kit.md`. F1 keeps that record's exact-file
rule for the runtime kit and departs from it only where its reason does not hold. The reuse-scout
records under `build/2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-a..d.md` name no guard
seam. The probe
`python tools/codebase-map/reuse_lookup.py "widen a gate leg guard to cover its suite import closure"`
ranked name-stem hits only: `legs`, `leg`, `covers`, `derive_closure_version`, `check_gate_wall`,
`check_guard_trips` and `derive_leg_argv`. None of them writes a guard, so no seam beyond those above
fits.

Recall terms used: `python tools/memory-recall/query.py "a suite leg guard that leaves out modules its import closure reaches" --terms "guard import closure py_reads guard gap directory guard kit.toml gate_leg gate-legs.json scoped bar stale green leg_factory"`
