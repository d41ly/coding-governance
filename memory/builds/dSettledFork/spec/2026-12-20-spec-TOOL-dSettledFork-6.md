# TOOL-dSettledFork-6 — a fixture run that parks a delegated decision reaches landing with no owner turn

**Status:** CLOSED · rev-2 · 2026-12-21 · node d · Tier-2 · base 21816741 · streams tooling · order 5

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-20-build-TOOL-dSettledFork-1-reuse-scout.md](../build/2026-12-20-build-TOOL-dSettledFork-1-reuse-scout.md) | research | TOOL-dSettledFork-1 TOOL-dSettledFork-2 TOOL-dSettledFork-3 TOOL-dSettledFork-4 TOOL-dSettledFork-5 |
| [2026-12-20-build-TOOL-dSettledFork-6-1-acceptance-ledger.md](../build/2026-12-20-build-TOOL-dSettledFork-6-1-acceptance-ledger.md) | log | — |
| [2026-12-21-build-TOOL-dSettledFork-1-agent-ledger.md](../build/2026-12-21-build-TOOL-dSettledFork-1-agent-ledger.md) | log | TOOL-dSettledFork-1 TOOL-dSettledFork-2 TOOL-dSettledFork-3 TOOL-dSettledFork-4 TOOL-dSettledFork-5 TOOL-dSettledFork-7 TOOL-dSettledFork-8 |
| [2026-12-21-build-TOOL-dSettledFork-1-runlog-cc1e3ce7.md](../build/2026-12-21-build-TOOL-dSettledFork-1-runlog-cc1e3ce7.md) | log | TOOL-dSettledFork-1 TOOL-dSettledFork-2 TOOL-dSettledFork-3 TOOL-dSettledFork-4 TOOL-dSettledFork-5 TOOL-dSettledFork-7 TOOL-dSettledFork-8 |
| [2026-12-21-build-TOOL-dSettledFork-6-deviation-11.md](../build/2026-12-21-build-TOOL-dSettledFork-6-deviation-11.md) | deviation | — |
| [2026-12-21-build-TOOL-dSettledFork-6-red-fix-10.md](../build/2026-12-21-build-TOOL-dSettledFork-6-red-fix-10.md) | red-fix | — |
| [2026-12-21-build-TOOL-dSettledFork-6-red-fix-11.md](../build/2026-12-21-build-TOOL-dSettledFork-6-red-fix-11.md) | red-fix | — |
| [2026-12-21-build-TOOL-dSettledFork-6-red-fix-8.md](../build/2026-12-21-build-TOOL-dSettledFork-6-red-fix-8.md) | red-fix | — |
| [2026-12-21-build-TOOL-dSettledFork-6-red-fix-9.md](../build/2026-12-21-build-TOOL-dSettledFork-6-red-fix-9.md) | red-fix | — |
| [2026-12-21-build-TOOL-dSettledFork-6-widen-13.md](../build/2026-12-21-build-TOOL-dSettledFork-6-widen-13.md) | widen | — |
| [2026-12-20-prompt-TOOL-dSettledFork-1-brief.md](../prompts/2026-12-20-prompt-TOOL-dSettledFork-1-brief.md) | research | TOOL-dSettledFork-1 TOOL-dSettledFork-2 TOOL-dSettledFork-3 TOOL-dSettledFork-4 TOOL-dSettledFork-5 |
| [2026-12-20-prompt-TOOL-dSettledFork-6-spec-brief.md](../prompts/2026-12-20-prompt-TOOL-dSettledFork-6-spec-brief.md) | research | — |
| [2026-12-21-prompt-TOOL-dSettledFork-6-fold.md](../prompts/2026-12-21-prompt-TOOL-dSettledFork-6-fold.md) | research | — |
| [2026-12-21-review-TOOL-dSettledFork-1-closing-diff-round1.md](../reviews/2026-12-21-review-TOOL-dSettledFork-1-closing-diff-round1.md) | diff-review | TOOL-dSettledFork-1 TOOL-dSettledFork-2 TOOL-dSettledFork-3 TOOL-dSettledFork-4 TOOL-dSettledFork-5 |

<!-- /gen:spec-records -->

## 1. Goal

One command carries a small build through a whole unattended run, from preflight to LANDED, past the three
stops that held dEarlyVerdict. No step of it is an owner's: no hand-off, no hold, no disposition record and
no typed line. The same command, pointed at the kits of an older commit, shows each stop where it stood.

## 2. Scope (IN)

- **S1** — A new script, `landing_run.py` of the unattended kit, run as `--fixture`. It builds a throwaway
  repository with a bare remote beside it, copies in the kits a run needs, and drives one build of one unit
  by the steps §4 lists. Observed by AC1.
- **S2** — The kit source is a switch. With no `--kits` the kits are the working tree's own bytes; with
  `--kits <rev>` they are that commit's. Nothing else differs between the two readings. Observed by AC1
  and AC2.
- **S3** — A red step does not end the run. The script prints one line per step, goes on to the last, and
  ends with one summary line and its exit code, so one reading of the base shows every stop.
  Observed by AC2.
- **S4** — The owner-free claim is read from what the run left behind, by `check_owner_free` as §4
  states it. Observed by AC1.
- **S5** — A run that could not be staged says so and exits apart from a red one. Observed by AC3.
- **S6** — The script leaves nothing behind: its scratch directory goes, and the calling repository is not
  written. Observed by AC4.
- **S7** — Its registration is a row of `tools/run-gates/selftest-budgets.txt`, carrying the reading the
  pass takes on node d, and its name in the list of `tools/unattended/kit.toml` that `govkit apply`
  withholds. It honours `FOREIGN_PREFIX_PROBE`, as each row of that file must. It is no leg of
  `tools/gate-legs.json`, for the reason F1 gives. Observed by AC5 and AC6.
- **S8** — `tools/unattended/README.md` gains a short section on the script: what it runs, the switch, its
  three exits and what it does not check. Observed by AC7.

## 3. Non-goals (OUT)

- Any change to the driver, the position engine, the hook or the record door. This unit drives what its
  siblings change, and a red step here is fixed in the sibling that owns it.
- The real lander and the real bar. The fixture has its own of both, §4 "What it does not check".
- Paying or refusing a held suite. The run lands its held leg OWED, so the ledger row of a granted suite run,
  which TOOL-dSettledFork-5 owns, is never read here and there is no edge to it.
- A run that hands off, holds or resumes. The existing suites stage those.
- An arm in `tools/unattended/unattended.test.sh`, which is slow.
- A help page. The script is for who edits the kit, and the kit's README is their page.

### Edges

- **consumes-from** `TOOL-dSettledFork-1` — the `--pick` flag, the picked row that leaves the build acting, and the `pick —` lines of `--landed`
- **consumes-from** `TOOL-dSettledFork-3` — the hook's answer to a red fix at `item — none`
- **consumes-from** `TOOL-dSettledFork-4` — the close that meets over a held OWED leg and records it as a pick

## 4. Design

### Where the code was read

Every reading is of BASE `21816741`.

| Fact | Where |
|---|---|
| The in-place landing with a stub lander, the shape this fixture takes | `tools/unattended/unattended.test.sh`, the arms headed "LANDED DERIVED FROM THE ADVERTISED TIP" |
| Under in-place landing `--landed` observes LANDED and writes no phase | `tools/unattended/unattended.sh#verb_landed` |
| `--park` knows no `--pick` | `tools/unattended/unattended.sh#verb_park` |
| Any open decision row answers `awaiting` | `tools/loop/position.py#derive_answer` |
| A held OWED leg blocks the close, with the hand-off text | `tools/unattended/unattended.sh#check_red_fixes_seen` |
| A write and a commit at `item — none` are refused before the red-fix lane is asked | `tools/hooks/scratch-guard.js#checkFreeAction` |
| A ledger row whose head is before the fix reads OWED, not RED | `tools/memory-tree/build_records.py#check_red_fix_seen` |
| A scratch directory removed on exit, read-only files included | `tools/unattended/commit_trailers.py#build_scratch_dir` |
| The kit's self-tests are rows of the budget file and never legs | `tools/unattended/kit.toml`, "THIS KIT'S SELF-TESTS ARE NOT GATE LEGS" |

### The fixture repository

`build_landing_repo` makes it under `build_scratch_dir`, with a short prefix because the kits' longest paths
meet the Windows path limit. It holds:

- a bare `o.git` as `origin`, and a work tree whose `main` is pushed before a branch `unit` is cut;
- the kits, at the tool root the calling repository has. The root is derived with `git rev-parse
  --show-prefix`, so no kit path is spelled and the script runs at any prefix;
- `.memory-tree.conf`, naming a two-row leg manifest, one row held by `chunk` `selftests`, and one routed
  path;
- `.unattended.conf`, with `LANDER_MODE="in-place"`, `RUN_CLAIMS="off"`, `RESUME_SCHEDULE="off"` and an empty
  `SELFTESTS_OWED_PATHS`;
- `bin/bar.sh`, a bar that exits 0, and `bin/lander.sh`, which answers `--prepare`, `--prepared`, `--carry`
  and `--land` as the suite's own stub does;
- a build `tRun` of one Tier-1 unit, `TOOL-tRun-1`, and one broken product file.

`write_kit_files` copies the kits named in a tuple `KIT_HOMES`: unattended, loop, memory-tree, policy, hooks,
run-gates, runlog and playbook. A run over those eight resolved every sibling the verbs asked for
(PINNED, 2026-12-20, node d). The working tree's copy takes tracked and unignored files, so a pass reads its
own uncommitted edits. A commit's copy comes from `git archive`.

The kits sit inside the fixture's own tree on purpose. Driven from outside it, the driver looked for the
policy, review and drift readers under the fixture's root, found none, and went on with those reads dark.

Every child runs with a cleaned environment: no `GIT_`, `GATE_`, `GOV_` or `CLAUDE` key of the caller, a
fixture session id, and `HOME` and `USERPROFILE` at an empty directory. Preflight refuses a run whose git
configuration arrives through the environment, so identity, hooks and signing are set in the repository's
own configuration.

### The steps

`run_landing` takes them in this order. Each is one entry of a tuple `STEPS`, and each reports once. The
commits and the records between them are staging, and a staging command that fails is a refusal, never a red
step.

| Step | What runs | Green when | The base |
|---|---|---|---|
| `preflight` | `--preflight` | exit 0 | green |
| `park` | `--park` with `--pick`, the item opening with the unit's id | exit 0, and the run-state file holds a `decision` row ending in that pick | red, "unknown argument" |
| `position` | `position.py tRun` | its line holds `answer act` | red, `awaiting` |
| `dispatch` | `--dispatch` of the unit, then its build commit and its spec CLOSED | exit 0 | green |
| `fix-write` | the hook, fed an edit of the broken file, at a card reading `item — none` | exit 0 | red |
| `fix-commit` | the hook, fed a commit command carrying the `Red-fix:` trailer | exit 0 | red |
| `fix-record` | the fix committed, then `build_records.py new red-fix` | exit 0 | green |
| `verifying` | `--phase` to VERIFYING | exit 0 and no `--handoff` in what it prints | red, the hand-off text |
| `close` | the review recorded, both attestations, the lander's `--prepare`, then `--close` | exit 0, and a row ends ` · pick land with the leg OWED` | red, `gates-green` unmet |
| `landed` | the lander's `--land`, then `--landed` | exit 0, `phase LANDED` printed, and the `RUN.md` of `origin/main` reads LANDING | red, the phase is VERIFYING |
| `picks` | what `--landed` printed | one `pick —` line per picked row of the run-state file, and at least two such rows | red, none |
| `owner-free` | what the run left | `check_owner_free` finds nothing | green |

Where `park` is red because the flag is unknown, the script parks the same decision without it. The base then
meets its second stop, the one that held dEarlyVerdict, instead of passing it by.

The card and the ledger are planted files. The card names the build, the unit, `item — none` and the head.
The ledger holds one `fail` row for the held leg at the commit before the fix, which opens the red-fix lane
and then reads OWED at the close. Before `fix-commit` the product file alone is staged, and the commit
command is one call with only `-q` and `-m`, since TOOL-dSettledFork-3 judges a commit by its index. The review
record names the range it read, because `closing-review-recorded` wants a commit between BASE and HEAD.

`check_owner_free` reads the run-state file and the build folder on the branch. It finds nothing where no
row's kind is `handoff`, `hold` or `override`, no `hold-code` fact is written, and no file name holds
`-disposition-`. On the base it is green because the script takes no owner's turn there either; that run
stops instead. It is red where a step was got past in the owner's name.

### What it prints

```text
landing-run: <step> · ok | RED · <what was read>
landing-run: LANDED | STOPPED · <green> of <all> steps · first red <step> | none · <n> driver calls · <s> s · kits <the tree | sha>
```

A red step's line carries the last line the verb printed. Exit 0 is every step green; exit 1 is any red step;
exit 2 is a fixture that could not be staged, with one line naming the command that failed. A run whose steps
do not match `STEPS`, each once, also exits 2, so a step dropped by an early return is never read as green.

With `FOREIGN_PREFIX_PROBE` set to `1` it stops after `preflight` and prints
`foreign-prefix-probe: stopped after 1 arm`, the line `tools/run-gates/foreign-prefix.gov.test.sh` reads.

### The cost

One invocation makes one full run and no more. On a run that meets no red it calls the driver nine times:
preflight, park, dispatch, the phase move, the review, two attestations, the close and landed. Beside those
it makes one position read, two hook calls, one record-door call and two lander calls. The rest is git.

A prototype of these steps was driven while this spec was written. It made one more driver call, `--status`,
which is dropped here because `--landed` already derives the phase.

- over the base kits, held outside the fixture: 62 s (PINNED, 2026-12-20, node d);
- the same with a planted green ledger row, so the close met: 53 s (PINNED, 2026-12-20, node d);
- over the working tree's eight kits, to LANDED, while other agents kept the node busy:
  110 s, of which `--status` took 9 s (PINNED, 2026-12-20, node d);
- over the base kits by `git archive`, the same load: 81 s (PINNED, 2026-12-20, node d).

So a quiet run is about a minute, and the close is the largest part of it. The pass takes its own readings,
AC1 and AC2, and the budget row is written from them.

### What it does not check

- `tools/push-main.sh`, `.githooks/pre-push` and the real bar. The stub lander pushes and the stub bar is
  green, so a landing refused by either is not seen here.
- That the planted card and ledger have the shape the kickoff engine and the runner write. Their own suites
  hold those shapes.
- The primary landing mode, where `--landed` writes the phase.
- The withheld half of the decision row, and the owner's keys. The fixture has no policy file, so each key
  has its default.
- That an agent would choose to pick. It shows that the verbs let it.

### Inventory

| Identifier | Kind | Graded by |
|---|---|---|
| `landing_run.py` | script of the unattended kit | `codebase-map coverage + freshness` |
| `build_landing_repo`, `write_kit_files`, `run_driver_verb`, `run_hook_call`, `run_landing`, `check_owner_free`, `print_step` | python functions, cell `py.function` | `lexicon naming predicates` |
| `STEPS`, `KIT_HOMES` | python constants | AC1 |
| `--fixture`, `--kits` | flags | AC1, AC2 |
| `unattended landing-run fixture` | row name in the budget file | AC5 |

### Migration

None. No record is re-read and no shape changes.

### Rollout

Last in the build, after the siblings it drives. It is withheld from `govkit apply`, so no adopter receives it.
No kit version moves here: the lander mints it.

### Files touched (estimate)

- `tools/unattended/landing_run.py` (new): S1 to S6, and the probe line of S7
- `tools/unattended/kit.toml`: the script's name in the withheld `project-owned` list, and one comment line
- `tools/run-gates/selftest-budgets.txt`: one row, its argv `python {prefix}/unattended/landing_run.py --fixture`
- `tools/unattended/README.md`: S8
- `memory/map/generated/symbols.json`, regenerated by the codebase-map kit's generator, its `--write`, and
  carried by the pass commit, since the pre-commit legs grade the map's freshness over the new script's
  symbols
- `memory/LIVE.md` and `memory/builds/dSettledFork/README.md`, the rows the hygiene leg's index render stages
  when the spec's status moves, carried by the same commit
- `memory/builds/dSettledFork/build/`: this unit's acceptance ledger (new)
- `memory/builds/dSettledFork/spec/2026-12-20-spec-TOOL-dSettledFork-6.md`

No rendered copy moves, so no render command is owed.

### Alternatives rejected

- An arm of `tools/unattended/unattended.test.sh`. That suite is slow and runs only on the owner's opt-in, so
  no agent could take either reading.
- Two runs in one invocation, the base and the tree. It doubles the cost, and a clone without that commit
  would refuse a reading it could have made.
- A shell script. Every step needs its output, its exit and its time, and the shell spends a process on each.

## 5. Production-readiness checklist

- security — no new write path in the repository. The script resolves the revision
  the caller types with `git rev-parse --verify --end-of-options`, and only the commit id it answers reaches
  `git archive`. It runs that commit's code in scratch, as the caller.
- perf / scale — one full run per invocation, about a minute, §4 "The cost".
- error / empty / loading states — a missing `git`, `bash` or `node`, an unknown revision and a failed staging
  command each exit 2 and name themselves; none reads as green.
- observability — one line a step as it ends, so a slow run shows where it is, and the summary's seconds.
- risks — the fixture drifts from a real run as the kits grow a new required key or item. It then reds at the
  step that asks for it, which is the notice wanted.
- testing — AC1 and AC2 are its green and its red.
- migration — none.
- user docs — the kit's README, S8. No page under `help/` names the kit's self-tests by script.

## 6. Acceptance criteria

The commands run from the worktree root. `$LR` is the new script, `landing_run.py` in `tools/unattended/`.

- **AC1** — When `python "$LR" --fixture` runs at the pass tip, it exits 0, prints
  every step of `STEPS` as `ok`, and its summary reads `LANDED` with `first red none`.
  Red when: any step is red, as a sibling's change missing or undone makes it.
  cost: one full run, about a minute on a quiet node d; the readings so far are §4 "The cost".
- **AC2** — When `python "$LR" --fixture --kits 21816741` runs, it exits 1, its
  summary reads `STOPPED` with `first red park`, and `position`, `fix-write`, `fix-commit`, `verifying`,
  `close` and `landed` are red too. AC1 is the green reading of the same command without the switch.
  Red when: the base reaches LANDED, or a step the base owes green, `preflight` or `dispatch`, is red.
  cost: one full run, as AC1. The main loop records both summary lines in the acceptance ledger.
- **AC3** — When `python "$LR" --fixture --kits 0000000` runs, it exits 2 and names
  the revision it could not read, and no step line is printed.
  Red when: it exits 1, which reads as a run that stopped, or falls back to the working tree's kits.
- **AC4** — When `git status --porcelain` and `git rev-parse HEAD` run before and after AC1 and AC2, each pair
  is equal, and no directory with the script's scratch prefix is left under the temp directory.
  Red when: a verb wrote to the calling repository, or a read-only git object kept the scratch directory.
- **AC5** — When `grep -n 'landing_run.py' tools/run-gates/selftest-budgets.txt tools/unattended/kit.toml` runs,
  it shows the row and the withheld list, `grep -c 'landing_run' tools/gate-legs.json` prints none, and the
  row's budget is the worst of the pass's readings of AC1, sized by that file's own rule, and at or under
  `DIRECT_CHECK_BOUND`.
  Red when: the script is a leg, ships to an adopter, or its budget makes it a slow suite.
  figure: the rule is the one `tools/run-gates/selftest-budgets.txt` states, and the bound is 300 s (PINNED, `DIRECT_CHECK_BOUND` in `tools/check-spec-tokens.py`).
- **AC6** — When `FOREIGN_PREFIX_PROBE=1 python "$LR" --fixture` runs, it exits 0,
  prints the `preflight` line and then `foreign-prefix-probe: stopped after 1 arm`, and no later step.
  Red when: the variable is ignored, which makes the row an undeclared whole run.
- **AC7** — When `grep -n 'landing_run.py' tools/unattended/README.md` runs, it shows a section naming the
  command, `--kits` and the three exits, and saying that the lander and the bar are stubs.
  Red when: the README is silent, or presents the run as proof of the real lander.

## 7. Gates

The close runs the plain bar once, after the last unit is terminal. No pass runs it, and no pass runs a
self-test suite.

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `codebase-map coverage + freshness` · `recall floor` · `recall floor arms` · `code record` · `docs` · `install-prefix (shipped surface)` · `slow suites carry the opt-in block` · `unattended kit gate` · `adopt program selftest` · `adopt instructions selftest` · `govkit selftest` · `policy fixtures` · `run-gates gov canary` · `profile-bar selftest` · `measure-legs selftest` · `run-gates turnstile` · `run-gates adopter e2e` · `run-gates run-log line` · `pre-push run-log line`

The self-test legs on that line are held from the plain bar, and the close names them OWED.

New arm: tools/unattended/landing_run.py · covers AC1 AC2 · the whole run; its failing case is the same command with `--kits 21816741` · none

The script's budget keeps it under the bound that makes a suite slow, so the main loop runs it directly, once
for each reading, at the close.

## 8. Open questions

- **F1 — is the fixture a leg?** The brief asks for one, on the bar or held. The code answers otherwise:
  `tools/unattended/kit.toml` records the owner's ruling of 2026-08-23 that this kit's self-tests are not
  gate legs, and `check_ac9_declarations` of `tools/unattended/runlog-writer.test.sh` holds the manifest to
  it. (a) A row of the budget file, which the on-demand runners and the daily remote schedule run; (b) a held
  leg with a ceiling; (c) a bar leg, which adds a minute to every push.
  RESOLVED (agent, 2026-12-20, delegated): (a). It gives the row a budget and a schedule and leaves the
  owner's ruling standing.
  options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18
- **F2 — which LANDED does it assert?** The brief says the record's terminal phase. Under in-place landing,
  the mode this repository runs, the record stays at LANDING and LANDED is derived from the remote's tip.
  (a) In-place, reading the derived phase and the pushed record's LANDING; (b) the primary mode, where the
  phase is written. (b) would test a landing dEarlyVerdict did not make.
  RESOLVED (agent, 2026-12-20, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F3 — does the run end at its first red step?** (a) No, it goes on, so one base reading shows all three
  stops and each sibling's red is seen; (b) yes, which costs less on a red run and shows only the first.
  RESOLVED (agent, 2026-12-20, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F4 — which files does `--kits` swap?** The brief names the driver and the position engine. (a) Every kit of
  `KIT_HOMES`, from one commit; (b) those two files over the tree's other kits. (b) mixes two versions that
  were never installed together, and leaves the hook's stop unseen on the base.
  RESOLVED (agent, 2026-12-20, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F5 — can the fixture carry the card?** (a) Yes, as a planted file, with two hook calls
  that took under 3 s each (PINNED, 2026-12-20, node d); (b) written by the kickoff engine, which adds a kit and its probes; (c)
  left out, which drops the third of dEarlyVerdict's stops.
  RESOLVED (agent, 2026-12-20, delegated): (a).
  options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18
- **F6 — what is the script called?** (a) `landing_run.py` with `--fixture`, the form `replay.py` and
  `fix_keeps.py` of the same kit have; (b) a `.test.sh` file, which the guards refuse to an agent by its name.
  RESOLVED (agent, 2026-12-20, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-20 · initial draft, from the spec brief
  `2026-12-20-prompt-TOOL-dSettledFork-6-spec-brief`, read at `21816741`.
- rev-2 · 2026-12-21 · §4 Files touched (estimate) · folds `2026-12-21-build-TOOL-dSettledFork-6-deviation-11`:
  the pass commit carries the regenerated symbol index and the two index rows its commit hooks require. No
  status, criterion label or criterion number moves.

## 10. Reuse audit

No existing seam fits a run that goes from preflight to LANDED in one fixture an agent may start. The kit's
suites each stage a slice, and the two that stage a close and a landing sit in the slow
`tools/unattended/unattended.test.sh`. What is taken from them is the shape of the in-place fixture: the bare
remote, the stub lander and the configuration. The code seams reused are
`tools/unattended/commit_trailers.py#build_scratch_dir` and `#run_git`, the interpreter block
`resolve_bash_py` that `tools/unattended/fix_keeps.py` already carries, and the `--fixture` form of
`tools/unattended/replay.py#run_fixture`. The planted ledger row has the shape
`tools/memory-tree/build_records.py#check_red_fix_seen_plant` writes. `tools/unattended/fixture-records/` was
read and not used: it holds playbook pieces and no run. No scout graded a listing for this unit.

The recall query found TOOL-dDerivedDocket-22, which derives LANDED from the advertised tip,
TOOL-dDerivedDocket-3, the in-place lander's contract, and TOOL-dUnstuckLanding-10, a landing that ended at a
hand-off by design. The code at `21816741` agrees with the first two.

Recall terms used: fixture run LANDED in-place landing stub lander preflight close landed throwaway repository bare remote parked decision end to end driver suite
