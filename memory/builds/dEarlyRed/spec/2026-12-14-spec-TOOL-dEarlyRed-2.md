# TOOL-dEarlyRed-2 — the roles suite's inherited reds: two roster lines within the 200 cap, arm 31's tag count read from the catalogue it grades, and ac4b and ac6a diagnosed

**Status:** CLOSED · rev-3 · 2026-12-19 · node d · Tier-2 · base 0ce348c9 · streams tooling · closes TOOL-dFreeFlow-20 · ratified 2026-12-14

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-14-build-TOOL-dEarlyRed-2-1-acceptance-ledger.md](../build/2026-12-14-build-TOOL-dEarlyRed-2-1-acceptance-ledger.md) | log | — |
| [2026-12-14-build-TOOL-dEarlyRed-2-deviation-1.md](../build/2026-12-14-build-TOOL-dEarlyRed-2-deviation-1.md) | deviation | — |
| [2026-12-14-build-TOOL-dEarlyRed-2-deviation-2.md](../build/2026-12-14-build-TOOL-dEarlyRed-2-deviation-2.md) | deviation | — |
| [2026-12-19-build-TOOL-dEarlyRed-1-agent-ledger.md](../build/2026-12-19-build-TOOL-dEarlyRed-1-agent-ledger.md) | log | TOOL-dEarlyRed-1 TOOL-dEarlyRed-3 TOOL-dEarlyRed-4 TOOL-dEarlyRed-5 TOOL-dEarlyRed-6 TOOL-dEarlyRed-7 TOOL-dEarlyRed-8 TOOL-dEarlyRed-9 TOOL-dEarlyRed-10 TOOL-dEarlyRed-12 TOOL-dEarlyRed-13 |
| [2026-12-20-build-TOOL-dEarlyRed-1-runlog-915d49c9.md](../build/2026-12-20-build-TOOL-dEarlyRed-1-runlog-915d49c9.md) | log | TOOL-dEarlyRed-1 TOOL-dEarlyRed-3 TOOL-dEarlyRed-4 TOOL-dEarlyRed-5 TOOL-dEarlyRed-6 TOOL-dEarlyRed-7 TOOL-dEarlyRed-8 TOOL-dEarlyRed-9 TOOL-dEarlyRed-10 TOOL-dEarlyRed-12 TOOL-dEarlyRed-13 |
| [2026-12-14-prompt-TOOL-dEarlyRed-1-brief.md](../prompts/2026-12-14-prompt-TOOL-dEarlyRed-1-brief.md) | research | TOOL-dEarlyRed-1 TOOL-dEarlyRed-3 TOOL-dEarlyRed-4 TOOL-dEarlyRed-5 TOOL-dEarlyRed-6 TOOL-dEarlyRed-7 |
| [2026-12-14-prompt-TOOL-dEarlyRed-1-spec-brief.md](../prompts/2026-12-14-prompt-TOOL-dEarlyRed-1-spec-brief.md) | research | TOOL-dEarlyRed-1 TOOL-dEarlyRed-3 TOOL-dEarlyRed-4 TOOL-dEarlyRed-5 TOOL-dEarlyRed-6 TOOL-dEarlyRed-7 |
| [2026-12-14-prompt-TOOL-dEarlyRed-2-1-prompt-writer.md](../prompts/2026-12-14-prompt-TOOL-dEarlyRed-2-1-prompt-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dEarlyRed-2-2-spec-writer.md](../prompts/2026-12-14-prompt-TOOL-dEarlyRed-2-2-spec-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dEarlyRed-2-fork.md](../prompts/2026-12-14-prompt-TOOL-dEarlyRed-2-fork.md) | research | — |
| [2026-12-19-prompt-TOOL-dEarlyRed-1-fold.md](../prompts/2026-12-19-prompt-TOOL-dEarlyRed-1-fold.md) | research | TOOL-dEarlyRed-1 TOOL-dEarlyRed-3 TOOL-dEarlyRed-4 |
| [2026-12-14-review-TOOL-dEarlyRed-1-landing-diff-review-round1.md](../reviews/2026-12-14-review-TOOL-dEarlyRed-1-landing-diff-review-round1.md) | diff-review | TOOL-dEarlyRed-1 TOOL-dEarlyRed-3 TOOL-dEarlyRed-4 TOOL-dEarlyRed-5 TOOL-dEarlyRed-6 TOOL-dEarlyRed-7 |

<!-- /gen:spec-records -->

## 1. Goal

`bash tools/roles/adopt-roles.test.sh` reds arms 8 and 31 on main, and dFreeFlow landed over them
under ask `TOOL-dFreeFlow-20`. Arm 8 reds because two shipped roster lines run past the 200
characters the roster verb refuses at when no policy kit answers. Arm 31's `ac6b` asserts a literal
`4 unit tag(s) resolved` where the catalogue now resolves five, and its `ac4b` and `ac6a` red beside
it for a cause nobody confirmed. This unit makes the lines fit, reads the count from the catalogue
the arm grades, and makes the other two print the evidence that names their cause, which the main
loop's suite run at VERIFYING reads (F1).

## 2. Scope (IN)

- **S1** — `tools/roles/agents/gov-tester.agent.md`: `description` becomes `Judges a red the bar
  attributed to this build.` and `mandatory` becomes `no — when Test hands it an OWN or blocking
  MIXED red, or a fix pass or the reason stage asks`. Observed by AC1, AC2 and AC3.
- **S2** — `tools/roles/agents/gov-prompt-writer.agent.md`: `mandatory` becomes `no — before each
  direct spawn of another role under prompts.author prompt-writer` and `output` becomes `a framing,
  to the driver`. The body's paragraph on the renderer keeps the fact the old output clause carried.
  Observed by AC1, AC2 and AC3.
- **S3** — The renders those two files feed, re-rendered and never edited by hand: the agent types
  `.claude/agents/gov-tester.md` and `.claude/agents/gov-prompt-writer.md` where their bytes move, by
  `python tools/roles/render_agents.py --write`, and the agent-roles roster of `AGENTS.md`, by the
  playbook kit's render. Observed by AC3.
- **S4** — Arm 31's `ac6b` reads its expected count from the `workflows.toml` its fixture copies:
  the distinct `checklist` and `orientation` values of its `[[workflow]]` entries other than `none`,
  parsed with `tomllib` inside the arm's own program and never through the checker's code. The case
  also asserts that count is above zero. Observed by AC4.
- **S5** — `ac4b` and `ac6a`: this pass changes nothing for either beyond S6's evidence lines,
  since no cause is confirmed (F1). The main loop's suite run at VERIFYING reads that evidence; a
  cause it names is fixed by the unit F1's resolution adds, and where both read `1` nothing more is
  owed. Observed by AC5.
- **S6** — Each of arm 31's cases that fails prints its evidence after its `<case> 0` line: the
  checker's or renderer's exit code, then a lead where the case has one, then its first three R9
  lines, or its first three output lines where it printed none. The leads: `ac6b` the expected count,
  `ac4b` each slot whose index shapes differ from its file's, up to three, and `ac6a` whether the
  plant landed. `ac4b` needs its lead because it reds with the renderer at exit 0, whose first output
  lines name no slot. A red then names its cause instead of only its label. Observed by AC5.

## 3. Non-goals (OUT)

- No change to `ROSTER_LINE_MAX`, to the roster verb, or to the playbook's one-line cap: the lines
  shrink to the cap.
- No edit of `tools/roles/handoff.py`, `tools/roles/check_roles.py` or
  `.claude/agents/gov-spec-writer.md`; the first is a sibling session's file.
- No other literal count in any kit suite: unit 3 sweeps the rest.
- No new arm. Arm 8 and arm 31 keep their assertion counts, so `FLOOR_ASSERTIONS` does not move.
- No change to either role's `reads`, `writes`, `rules`, `never` or body beyond S2's sentence.
- No kit version constant moves: the lander mints each kit's bump.

### Edges

- **hands-off** `TOOL-dEarlyRed-3` — every literal count of a tree fact in a kit suite other than
  arm 31's tag count, swept and derived there.

## 4. Design

### Arm 8: two lines past the cap

The roster verb composes `- <slot>: <description> <when>. Output: <output>.`, where `<when>` is
`Optional, ` and the `mandatory` text after `no — ` (`tools/roles/handoff.py#print_roster`). The cap
is the census cap `roster-line`, `ROSTER_LINE_MAX` 200 (`tools/roles/handoff.py@aa6000e4:396`), and
with no policy kit, or a refused read, `read_cap_answer` answers it under `refuse`
(`tools/roles/roles_lib.py#read_cap_answer`). Arm 8's fixture copies no policy kit, so its roster
call refuses on the first line past 200, and the arm's "one line per role file" case reds.

Measured at writing with `python -B tools/roles/handoff.py roster`, whose stderr warned under this
repository's `warn`: gov-tester 276 characters and gov-prompt-writer 241, both PINNED at `0ce348c9`.
The S1 and S2 texts compose 196 and 183 characters, DERIVED by the same verb. The removed clause
"and answers the Test step's question" restates the `mandatory` text's reason stage; the removed
output clause is the body's paragraph that opens "The renderer reads your return"
(`tools/roles/agents/gov-prompt-writer.agent.md@d25f3c09:26`).

### Arm 31: a literal count of a tree fact

`ac6b` asserts `"4 unit tag(s) resolved" in out` (`tools/roles/adopt-roles.test.sh@4fe02356:1731`).
The checker prints `len(named_units)`, every checklist and orientation tag other than `none` that
names a declared unit (`tools/roles/check_roles.py@caddc14d:1136`). `TOOL-dBoundRoles-111` added
`unit.orient.reader` to the catalogue, so the copied `workflows.toml` now names five distinct tags
(`tools/roles/workflows.toml@402150f9:91`). The arm's program already holds the catalogue's text as
`held`; S4 parses it and asserts `"%d unit tag(s) resolved" % n` with `n` above zero. The guard
derives its figure from the file, never from the checker's set, so the two share no state.

### ac4b and ac6a

`ac4b` renders the fixture with `render_agents.py --write` and compares the role index's `shapes`
with each role file's `shapes` line (`tools/roles/adopt-roles.test.sh@4fe02356:1764`). `ac6a` plants
`unit.orient.nothing` by a literal text replace of the first entry holding
`orientation = "unit.orient.verifier-cold"` followed by `enforced-by = ["spawn-guard.js spawn
guard"]`, which is the `closing-review` entry at BASE (`tools/roles/workflows.toml@402150f9:239`),
and asserts one R9 line naming it. Reading the code does not decide why either reds, and no suite
run may decide it before VERIFYING, the first phase gate-guard admits a suite in
(`tools/unattended/gate-guard.js@e42921a2:166`); the main loop's suite run there does, through S6.
S6 makes every later red of the arm name its evidence, the left-shift of the same class.

### Files touched (estimate)

- `tools/roles/agents/gov-tester.agent.md`
- `tools/roles/agents/gov-prompt-writer.agent.md`
- `tools/roles/adopt-roles.test.sh`
- `.claude/agents/gov-tester.md`
- `.claude/agents/gov-prompt-writer.md`, where its render moves
- `AGENTS.md`
- `.governance/instructions.lock`, the blob of its `AGENTS.md` row, which `render_playbook.py
  --render-scope charter` re-stamps on every `AGENTS.md` write
  (`tools/playbook/instruction_units.py#write_lock_row`), committed beside it

### Alternatives rejected

- Raising the cap, or pinning `roster-line` to `warn` in the fixture. The cap is the playbook's
  one-line region's, and the arm's refusal case is what proves it holds.
- Asserting `ac6b` against the checker's own `named_units`. The guard would share the state it
  guards, the charter's `[class]`.
- Re-deriving ac4b's and ac6a's fixes from code reading alone. Two readings fit and neither was
  observed; a fix chosen by preference is a fork decided silently.

## 5. Production-readiness checklist

- security — no new write path or surface: two role front-matter values and their renders.
- perf / scale — none: the arm parses one file it already holds.
- error / empty / loading states — a catalogue naming no tag reds `ac6b` through its above-zero
  assertion rather than passing on `0 unit tag(s) resolved`.
- observability — S6's evidence lines on each failing case.
- risks — the two descriptions are what a harness shows when it lists agent types; the shortened
  gov-tester text drops its second clause, which the `mandatory` text carries.
- testing — arm 8 and arm 31 of the roles suite, observed red at BASE and green at the close by the
  main loop.
- migration — none: an adopter's next render takes the new lines.
- user docs — none: no page under `help/` quotes either line.

## 6. Acceptance criteria

- **AC1** — When `python -B tools/roles/handoff.py roster` runs at the unit's commit, it exits 0,
  its stderr carries no `BUDGET WARN` line, and `awk 'length > 200'` over its stdout prints nothing.
  Red when: a line past the cap stays, as BASE's gov-tester and gov-prompt-writer lines do.
  figure: 200 is `ROSTER_LINE_MAX`; the two BASE lengths are PINNED at `0ce348c9`.
- **AC2** — When a `python -c` that puts `tools/roles` on `sys.path`, patches
  `roles_lib.read_cap_answer` to return `(200, "refuse", "fixture")` and calls
  `handoff.print_roster("memory")` runs, it raises nothing and prints one line per file of
  `tools/roles/agents/` ending `.agent.md`.
  Red when: the refuse branch the fixture's missing policy kit takes refuses a line, as at BASE.
  figure: the line count is DERIVED from the agents directory at the run.
- **AC3** — When `git grep -c 'Judges a red the bar attributed to this build\. Optional' --
  AGENTS.md` and `git grep -c 'a framing, to the driver\.$' -- AGENTS.md` run, each prints
  `AGENTS.md:1`, and
  `git grep -n "answers the Test step's question" -- AGENTS.md .claude/agents/gov-tester.md
  tools/roles/agents/gov-tester.agent.md` prints nothing.
  Red when: a render still carries the old line, so the renders and their sources disagree.
- **AC4** — When `git grep -nF '"4 unit tag(s) resolved"' -- tools/roles/adopt-roles.test.sh` runs
  it prints nothing, and `git grep -nF 'tomllib' -- tools/roles/adopt-roles.test.sh` prints a line
  inside arm 31's program.
  Red when: the literal count stays, so the next tag the catalogue gains reds the arm again.
  permission: the arm itself is observed green by the main loop's suite run at VERIFYING, the
  `New arm:` line of §7.
- **AC5** — When `git grep -nF 'evidence' -- tools/roles/adopt-roles.test.sh` runs, it prints a line
  inside arm 31's program, and `git grep -nE 'ac4b|ac6a' -- tools/roles/adopt-roles.test.sh` shows
  each case's failing branch printing that evidence after its `0` line.
  Red when: the arm's reds still name only their labels, so the VERIFYING run F1 defers to reads no
  cause.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `roles catalogue` · `roles adopter self-test` · `check-wiring self-test` · `policy fixtures` · `playbook render wiring` · `playbook parity` · `govkit selftest`

`roles catalogue` grades the two role files. `check-wiring self-test`, `policy fixtures` and `govkit
selftest` are the legs whose guards name `.claude/` or `AGENTS.md`. The two playbook legs grade the
`AGENTS.md` render. `roles adopter self-test` is the roles suite, which the close runs directly at
VERIFYING.

New arm: tools/roles/adopt-roles.test.sh · covers AC1 AC2 · arm 8, moved: its roster case seen red at BASE, where gov-tester's line refuses, and green at the unit's commit · none
New arm: tools/roles/adopt-roles.test.sh · covers AC4 AC5 · arm 31, moved: `ac6b`, `ac4b` and `ac6a` seen red at BASE; `ac6b` green at the unit's commit, `ac4b` and `ac6a` green at the close, by this unit or the unit F1's resolution adds · none

## 8. Open questions

- **FACT-QUESTION · F1 — What reds `ac4b` and `ac6a` on main?** The probe first written here, the
  roles suite run in a clone of BASE on a branch no run-state record names, is withdrawn: while the
  run is at BUILDING, `tools/unattended/gate-guard.js` refuses a self-test suite on the run's branch,
  and running it on another branch routes around that refusal. A direct `check_roles.py` run over a
  scratch kit copy proves nothing, since the copy is no git repository, the unit join is unarmed and
  no R9 line can print. The probe is the main loop's run of `bash tools/roles/adopt-roles.test.sh` at
  VERIFYING, the first phase gate-guard admits a suite in, and for a touched kit's slow suite with no
  typed grant once TOOL-dEarlyRed-4 lands. The observation that decides it is S6's evidence line
  under each `0` case of arm 31. Liveness: that run can print `ac4b 1` and `ac6a 1`, which answers
  "no cause on main" and makes the fix none.
  The causes that evidence may name, each fixed where it lies:
  - (a) The plant no longer lands, so `ac6a` checks a clean catalogue: locate the entry by parsing
    for `name = "closing-review"` and assert the text changed before the check.
  - (b) A second R9 line beside the planted one: assert the planted line is present and count R9
    lines against the clean run's set rather than against one.
  - (c) The renderer or the checker exits non-zero in the fixture for a reason outside the case:
    fix the role or catalogue text that reason names, or file an ask naming a sibling's file.
  - (d) Any other cause: the fix the evidence names, or an ask where it lies in a sibling's file.
  - (e) The pass owes no cause: this unit builds S1 to S6 as written and changes nothing for `ac4b`
    or `ac6a` beyond S6's evidence lines. Where the VERIFYING run shows either red, the cause its
    evidence names, one of (a) to (d), is fixed by a unit the main loop adds to the roster with
    `--rescope dEarlyRed --act add` (`tools/unattended/PROTOCOL.template.md@e42921a2:676`), specced
    from that evidence and built before the close; where both read `1`, nothing more is owed.
  Recommendation: (e); (a) to (d) each presuppose a cause observed before the build, which no run
  this phase admits can observe.
  RESOLVED (agent, 2026-12-14, delegated): (e), the VERIFYING suite run reads S6's evidence and an
  added unit fixes any cause it names.
  options: (e) · pick: (e) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-14 · initial draft from the shared spec brief
  `2026-12-14-prompt-TOOL-dEarlyRed-1-spec-brief`, unit 2, grounded at `0ce348c9`.
- rev-2 · 2026-12-14 · §1 S5 §4 AC5 §7 §8 · fold: F1 resolved by
  `2026-12-14-prompt-TOOL-dEarlyRed-2-fork`. Its probe moves to the main loop's roles suite run at
  VERIFYING, reading S6's evidence; this pass changes nothing for `ac4b` or `ac6a` beyond S6, and a
  cause that run names is fixed by a unit added with `--rescope`. No status and no criterion's label
  or number changes.
- rev-3 · 2026-12-19 · §2 S6 · §4 Files touched · §7 · folds two deviation records:
  `2026-12-14-build-TOOL-dEarlyRed-2-deviation-1` (§4 Files touched: the `AGENTS.md` render re-stamps
  `.governance/instructions.lock`) and `2026-12-14-build-TOOL-dEarlyRed-2-deviation-2` (S6: `ac6b`,
  `ac4b` and `ac6a` print a lead line). §7 names `govkit selftest`, whose guard `AGENTS.md` trips. No
  criterion moves.

## 10. Reuse audit

No new mechanism: the unit edits two role files, re-renders through the roles and playbook kits'
own renderers, and edits one arm. The seams: `tools/roles/handoff.py#print_roster`, measured as the
acceptance probe; `tools/roles/render_agents.py`, the agent-type render; and arm 31's own program,
which already holds the catalogue text it parses. `python tools/codebase-map/reuse_lookup.py "a
suite asserts a literal count of tree facts"` ranked generic `tree`, `counts` and `fact` names and
no derived-count helper a shell suite could call. The ask `TOOL-dFreeFlow-20` and its SEV row,
measured at `c9e179d5`, give the same two lengths and the same tag count this spec measured at
`0ce348c9`; the two agree.
Recall terms used: roster line 200 characters cap gov-tester gov-prompt-writer arm 31 unit tag
resolved catalogue literal count.
