# TOOL-dSteadyHold-9 — the policy fixtures green: the guard-mirror cases seed a census row and commit only what they staged

**Status:** CLOSED · rev-1 · 2026-12-23 · node d · Tier-2 · base e0f261ed · streams tooling · closes TOOL-dTotalRecall-101

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dSteadyHold-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dSteadyHold-1-agent-ledger.md) | log | TOOL-dSteadyHold-1 TOOL-dSteadyHold-2 TOOL-dSteadyHold-3 TOOL-dSteadyHold-4 TOOL-dSteadyHold-5 TOOL-dSteadyHold-6 TOOL-dSteadyHold-7 TOOL-dSteadyHold-8 TOOL-dSteadyHold-10 |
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

<!-- /gen:spec-records -->

## 1. Goal

The daily held job's run 51049694464 ends the policy fixtures at dcfa9270 in a traceback. The three
guard-mirror cases run `mirror --write` over a policy file whose first budget names a path the cap census
holds no row for, so no mirror is written, and the branch-green case then commits an empty index. This unit
seeds the census row the fixture's budget needs and makes each case commit only what it staged.

## 2. Scope (IN)

The held-step log is `held_policy_fixtures.txt` under the build's scratch `jobs/` folder, read at
writing time. It holds four `WRONG` checks and one traceback, and no case after the traceback ran.

- **S1** — `build_guard_repo` in `tools/policy/check_policy.py` writes a cap-census row naming
  `BIG_FILE`, `.claude/skills/x/SKILL.md`, into its kit copy's `caps.toml`, in the shape the census's
  own rows take. Today `mirror --write` refuses with `budgets.".claude/skills/x/SKILL.md":
  .claude/skills/x/SKILL.md names no row of the cap census`. Observed by AC1.
- **S2** — The four `WRONG` checks go green with S1: `the row committed` and the mirror-staged check,
  for each of `guard-mirror-render` and `guard-mirror-beside-catalogue`. Observed by AC2.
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
`GUARD_POLICY`, whose first budget is `"{BIG_FILE}" = 100`. `budgets.read_cap_home` refuses a cap with
no census row (`tools/policy/budgets.py@7fadb5ddf339`, at `def read_cap_home`), and the census names
exact paths, `.claude/skills/unattended/SKILL.md` among them, so the planted `x` skill matches none.
The fixture plants a budget for a file it also creates, so its census copy needs the row the shipped
census would carry for a real file. S1 appends one, so the fixture's kit reads its own census as an
install does.

S3 closes the traceback's class. `run_fixture_git` raises on any non-zero exit, so a case that assumes an
earlier step staged something dies on the commit and takes every later case with it. The branch-green
case checks the index first, with `git diff --cached --quiet`, and records the empty index as its
failure. A fixture that dies there hides the cases after it, which is why S4 owes a full run.

### Files touched (estimate)

- `tools/policy/check_policy.py`

### Alternatives rejected

- Pointing `BIG_FILE` at a path the shipped census names. The fixture would then grade this repository's
  real cap, and a later census edit would move the fixture.
- Catching `CalledProcessError` around the whole case. It turns every git failure into a silent pass of
  the checks not yet recorded.

## 5. Production-readiness checklist

- security — N/A: the guard's rules are unchanged; the fixture's temporary repository gains one row.
- perf / scale — N/A: one row and one `git diff --cached --quiet` per case.
- error / empty / loading states — S3: an empty index is a named `WRONG` check.
- observability — the failing case names itself where a traceback named a git command line.
- risks — the census row's shape drifting from the census's rules; S1 writes the shape its own rows take.
- testing — AC1 to AC4 are direct runs of the fixture's own cases.
- migration — N/A: no stored shape changes.
- user docs — N/A: no adopter-facing behaviour changes.

## 6. Acceptance criteria

- **AC1** — When `check_policy.py --fixture guard-mirror-render` runs, its `the row committed` check
  reads `mirror --write` exit 0 and stdout opening `policy: mirror written`.
  Red when: the census row is left out of the fixture's copy.
- **AC2** — When `check_policy.py --fixture guard-mirror-beside-catalogue` runs, both its checks read
  as planted, and no line holds `WRONG`.
  Red when: S1 is reverted.
- **AC3** — When the branch-green case runs with its mirror render stubbed to write nothing, it prints
  one `WRONG` line naming `guard-mirror-branch-green` and the fixture continues to its next case.
  Red when: the commit runs over an empty index.
  fixture: the branch-green case with its `mirror --write` refused by a census copy holding no row.
- **AC4** — When each case after the mirror cases runs alone, `check_policy.py --fixture guard-run-live`
  among them, none prints a `Traceback`, and the unit's acceptance ledger quotes each red case's line.
  Red when: a case after the mirror cases is left unread.
  permission: the run of every case at once is the held `policy fixtures` leg, the owner's `slow suites:`.

## 7. Gates

`policy fixtures` · `policy check` · `memory hygiene` · `lexicon naming predicates`

The close runs the bar once. The policy fixtures are a held suite: they run only on the owner's typed
`slow suites:`, and until then they are named owed. No arm is new, so no `New arm:` line is owed.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft, from the held-step log of run 51049694464 and the code at e0f261ed.

## 10. Reuse audit

The seams are `build_guard_repo`, extended by one census row in its kit copy, and `run_fixture_git`'s
callers, guarded where a commit assumes a staged change. Beyond them, no existing seam fits: no fixture
helper writes a census row today.

Recall terms used: "why do the records kits' held self-test suites red on the daily held job runner"
--terms "held self-test red daily job runner environment 8.3 TEMP MSYS TMPDIR fixture stale arm"
