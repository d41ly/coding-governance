# TOOL-dSteadyHold-9 — the policy fixtures green: the guard-mirror cases seed a census row and commit only what they staged

**Status:** CLOSED · rev-2 · 2026-12-23 · node d · Tier-2 · base e0f261ed · streams tooling · closes TOOL-dTotalRecall-101

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dSteadyHold-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dSteadyHold-1-agent-ledger.md) | log | TOOL-dSteadyHold-1 TOOL-dSteadyHold-2 TOOL-dSteadyHold-3 TOOL-dSteadyHold-4 TOOL-dSteadyHold-5 TOOL-dSteadyHold-6 TOOL-dSteadyHold-7 TOOL-dSteadyHold-8 TOOL-dSteadyHold-10 TOOL-dSteadyHold-11 |
| [2026-12-23-build-TOOL-dSteadyHold-9-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dSteadyHold-9-1-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-dSteadyHold-9-deviation-33.md](../build/2026-12-23-build-TOOL-dSteadyHold-9-deviation-33.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyHold-9-deviation-34.md](../build/2026-12-23-build-TOOL-dSteadyHold-9-deviation-34.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyHold-9-deviation-35.md](../build/2026-12-23-build-TOOL-dSteadyHold-9-deviation-35.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyHold-9-deviation-36.md](../build/2026-12-23-build-TOOL-dSteadyHold-9-deviation-36.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyHold-9-deviation-37.md](../build/2026-12-23-build-TOOL-dSteadyHold-9-deviation-37.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyHold-9-deviation-38.md](../build/2026-12-23-build-TOOL-dSteadyHold-9-deviation-38.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyHold-9-deviation-39.md](../build/2026-12-23-build-TOOL-dSteadyHold-9-deviation-39.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyHold-9-deviation-40.md](../build/2026-12-23-build-TOOL-dSteadyHold-9-deviation-40.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyHold-9-deviation-41.md](../build/2026-12-23-build-TOOL-dSteadyHold-9-deviation-41.md) | deviation | — |
| [2026-12-23-prompt-TOOL-dSteadyHold-9-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dSteadyHold-9-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dSteadyHold-9-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dSteadyHold-9-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dSteadyHold-9-fold.md](../prompts/2026-12-23-prompt-TOOL-dSteadyHold-9-fold.md) | research | — |
| [2026-12-23-review-TOOL-dSteadyHold-1-diff-review-round1.md](../reviews/2026-12-23-review-TOOL-dSteadyHold-1-diff-review-round1.md) | diff-review | TOOL-dSteadyHold-1 TOOL-dSteadyHold-2 TOOL-dSteadyHold-3 TOOL-dSteadyHold-4 TOOL-dSteadyHold-5 TOOL-dSteadyHold-6 TOOL-dSteadyHold-7 TOOL-dSteadyHold-8 TOOL-dSteadyHold-10 |

<!-- /gen:spec-records -->

## 1. Goal

The daily held job's run 51049694464 ends the policy fixtures at dcfa9270 in a traceback. The three
guard-mirror cases run `mirror --write` in a kit copy that lacks a module the reader imports, over a policy
file setting two caps the cap census holds no row for. No mirror is written, and the branch-green case then
commits an empty index. This unit completes the kit copies, seeds the census rows the fixture's budgets need
and makes each case commit only what it staged.

## 2. Scope (IN)

The held-step log is `held_policy_fixtures.txt` under the build's scratch `jobs/` folder, read at
writing time. Its counts are PINNED to that log: eight `WRONG` checks and one traceback, and no case after
the traceback ran.

- **S1** — `build_guard_repo` in `tools/policy/check_policy.py` appends `GUARD_CAPS` to its kit copy's
  `caps.toml`: two cap-census rows, one per `GUARD_POLICY` budget the shipped census lacks, `BIG_FILE`,
  `.claude/skills/x/SKILL.md`, and `small.md`, in the shape the census's own rows take. With `BIG_FILE`'s
  row alone the policy file still does not validate, on its next line. Before it, `mirror --write` refuses
  with `budgets.".claude/skills/x/SKILL.md":
  .claude/skills/x/SKILL.md names no row of the cap census`. Observed by AC1.
- **S2** — All eight `WRONG` checks go green. Four are the mirror cases': `the row committed` and the
  mirror-staged check, for each of `guard-mirror-render` and `guard-mirror-beside-catalogue`. One is
  `guard-other-paths`' and two are `resolution-derived-default`'s, green once the kit copies hold
  `presets.py` (§4). One is `mirror-worktree-loosened`'s, green once `HOOK_FILES` also copies the spawn
  guard's `messages.json` and the hooks kit's `render-message.js`. AC2 observes the mirror cases, and a
  lone `--fixture` run of each other case observes the rest.
- **S3** — `guard-mirror-branch-green` commits the regenerated mirror only when the index holds a
  staged change. An empty index is a `WRONG` check naming the case, never a `CalledProcessError` out of
  `run_fixture_git`. Observed by AC3.
- **S4** — The fixture runs every case to its end once S1 to S3 land. Each case the traceback kept
  from running, the `GUARD_INPUTS` and `GUARD_RUN` cases and the rest after them, is read from that
  run, and a case red there is fixed in its kit or classed with its log line. Observed by AC4.

## 3. Non-goals (OUT)

- The cap census of this repository, `tools/policy/caps.toml`. Its rows describe this tree's files, and
  a row for the fixture's planted path belongs in the fixture's copy alone.
- The guard's rules and the mirror's render.
- Every policy fixture case the log reports `RED as planted` or green.

### Edges

none

## 4. Design

`build_repo` copies this kit's `caps.toml` into the fixture's kit folder
(`tools/policy/check_policy.py@14bfeabb7d4f`, at `def build_repo`), and `build_guard_repo` writes
`GUARD_POLICY`, whose first budget is `"{BIG_FILE}" = 100`. The refusal the log prints is a problem
`check_budgets` reports for a cap with no census row (`tools/policy/budgets.py@7fadb5ddf339`, at
`def check_budgets`), reached through `policy.validate`. The census names exact paths,
`.claude/skills/unattended/SKILL.md` among them, so the planted `x` skill matches none. The fixture plants
budgets for files it also creates, so its census copy needs the rows the shipped census would carry for
real files. S1 appends them, so the fixture's kit reads its own census as an install does.

The missing rows alone do not stop the write. `validate` imports `presets.py` for every file, and the
guard fixture's kit copy lacks it. With both rows and no `presets.py` the write still refuses. With
`presets.py` and no row it exits 0, rendering the last valid revision instead of the fixture's file. So
`READER_FILES`, the list every kit copy that runs the reader takes, carries `presets.py`, and each mirror
case also checks that the render holds `BIG_FILE`'s budget at the policy file's 100. That check is the one
that reds on a missing row.

S3 closes the traceback's class. `run_fixture_git` raises on any non-zero exit, so a case that assumes an
earlier step staged something dies on the commit and takes every later case with it. The branch-green
case checks the index first, with `git diff --cached --quiet`, and records the empty index as its
failure. A fixture that dies there hides the cases after it, which is why S4 owes a full run.

### Files touched (estimate)

- `tools/policy/check_policy.py`
- `tools/govkit/registry.toml`, the `policy fixtures` leg's guard, which gains six paths, one of them the
  folder `tools/roles/agents/` in place of one agent file. The fixture's own guard-trace and
  `fixtures-guard-census` checks red on a file a case reads that no guard entry covers
- `tools/gate-legs.json`, which `leg_factory.py` renders from that registry
- `memory/builds/dSteadyHold/build/2026-12-23-build-TOOL-dSteadyHold-9-1-acceptance-ledger.md`, the
  acceptance ledger a closed Tier-2 unit owes
- `memory/map/generated/symbols.json`, regenerated, since three new functions move the map's symbols

### Alternatives rejected

- Pointing `BIG_FILE` at a path the shipped census names. The fixture would then grade this repository's
  real cap, and a later census edit would move the fixture.
- Catching `CalledProcessError` around the whole case. It turns every git failure into a silent pass of
  the checks not yet recorded.

## 5. Production-readiness checklist

- security — N/A: the guard's rules are unchanged; the fixture's temporary repository gains two census rows.
- perf / scale — N/A: two census rows, and one `git diff --cached --quiet` in the branch-green case.
- error / empty / loading states — S3: an empty index is a named `WRONG` check.
- observability — the failing case names itself where a traceback named a git command line.
- risks — the census row's shape drifting from the census's rules; S1 writes the shape its own rows take.
- testing — AC1 to AC4 are direct runs of the fixture's own cases.
- migration — N/A: no stored shape changes.
- user docs — N/A: no adopter-facing behaviour changes.

## 6. Acceptance criteria

- **AC1** — When `check_policy.py --fixture guard-mirror-render` runs, its `the row committed` check
  reads `mirror --write` exit 0 and stdout opening `policy: mirror written`, and its `the render` check
  reads `BIG_FILE`'s budget at 100.
  Red when: either census row is left out of the fixture's copy, on `the render` check, since the write
  then exits 0 over the last valid revision.
- **AC2** — When `check_policy.py --fixture guard-mirror-beside-catalogue` runs, its three checks,
  `the row committed`, `the render` and the mirror staged beside the row, read as planted, and no line
  holds `WRONG`.
  Red when: S1 is reverted, on `the render` check.
- **AC3** — When the branch-green case runs with its mirror render stubbed to write nothing, it prints
  three `WRONG` lines naming `guard-mirror-branch-green`, for the render, the mirror staged and the empty
  index, and the fixture continues to its next case.
  Red when: the commit runs over an empty index.
  fixture: the branch-green case through `run_guard_case`, with its `mirror --write` stubbed to write
  nothing. A census copy holding no row does not serve: the write then renders the last valid revision.
- **AC4** — When each case after the mirror cases runs alone, `check_policy.py --fixture guard-run-live`
  among them, none prints a `Traceback`, and the unit's acceptance ledger quotes each red case's line.
  Red when: a case after the mirror cases is left unread.
  permission: the run of every case at once is the held `policy fixtures` leg, the owner's `slow suites:`.

## 7. Gates

`policy fixtures` · `policy check` · `memory hygiene` · `lexicon naming predicates` · `adopt instructions selftest` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `run-gates canary` · `run-gates gov canary` · `measure-legs selftest` · `recall floor` · `recall floor arms`

The legs after the first four are the ones whose guards §4's registry, manifest and `memory/` paths trip.
The close runs the bar once. The policy fixtures are a held suite: they run only on the owner's typed
`slow suites:`, and until then they are named owed.

New arm: tools/policy/check_policy.py · covers AC1 AC2 · `the render` check in each mirror case, seen red with no census row and with `BIG_FILE`'s row alone · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft, from the held-step log of run 51049694464 and the code at e0f261ed.
- rev-2 · 2026-12-23 · §1 · §2 S1 S2 · §4 · §5 · §6 AC1 AC2 AC3 · §7 · §10 · the fold of
  `2026-12-23-prompt-TOOL-dSteadyHold-9-fold`, folding
  `2026-12-23-build-TOOL-dSteadyHold-9-deviation-33` (§2: the log's eight `WRONG` checks, and S2's reach),
  `2026-12-23-build-TOOL-dSteadyHold-9-deviation-34` (S1: two census rows; §5 follows),
  `2026-12-23-build-TOOL-dSteadyHold-9-deviation-35` (§4: the kit copies carry `presets.py`; §1 follows),
  `2026-12-23-build-TOOL-dSteadyHold-9-deviation-36` (AC1 and AC2: the render check; §7 declares it),
  `2026-12-23-build-TOOL-dSteadyHold-9-deviation-37` (AC3: three `WRONG` lines, and its fixture),
  `2026-12-23-build-TOOL-dSteadyHold-9-deviation-38` (§4: the refusal is `check_budgets`' problem),
  `2026-12-23-build-TOOL-dSteadyHold-9-deviation-39` (§10: the census-row helpers that exist),
  `2026-12-23-build-TOOL-dSteadyHold-9-deviation-40` (§4: the leg's guard joins Files touched; §7 names the
  legs it trips) and `2026-12-23-build-TOOL-dSteadyHold-9-deviation-41` (§4: the acceptance ledger and the
  map's symbols join Files touched).

## 10. Reuse audit

The seams are `build_guard_repo`, extended by two census rows in its kit copy, `READER_FILES`, extended by
`presets.py`, and `run_fixture_git`'s callers, guarded where a commit assumes a staged change. Appending a
planted census row has a seam too: `tools/policy/check_policy.py#seed_budget_pin` and the `budgets-home`
case each append one to a census copy. `GUARD_CAPS` is appended through `write_edit`, as `seed_budget_pin`
does it, in the shape `HOME_ROW` and `EXEMPT_ROW` take. For the empty-index check no existing seam fits: at
e0f261ed no fixture helper read whether the index holds a staged change.

Recall terms used: "why do the records kits' held self-test suites red on the daily held job runner"
--terms "held self-test red daily job runner environment 8.3 TEMP MSYS TMPDIR fixture stale arm"
