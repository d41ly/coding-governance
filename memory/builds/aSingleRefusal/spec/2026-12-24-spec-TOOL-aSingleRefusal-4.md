# TOOL-aSingleRefusal-4 — a crashed limits check is not read as a breach, and each rule of the two hooks has an arm that can fail

**Status:** CLOSED · rev-3 · 2026-12-24 · node a · Tier-2 · base e0f261ed · streams tooling · order 4

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-24-build-TOOL-aSingleRefusal-1-1-acceptance-ledger.md](../build/2026-12-24-build-TOOL-aSingleRefusal-1-1-acceptance-ledger.md) | log | TOOL-aSingleRefusal-1 TOOL-aSingleRefusal-2 TOOL-aSingleRefusal-3 TOOL-aSingleRefusal-5 TOOL-aSingleRefusal-7 |
| [2026-12-24-build-TOOL-aSingleRefusal-1-agent-ledger.md](../build/2026-12-24-build-TOOL-aSingleRefusal-1-agent-ledger.md) | log | TOOL-aSingleRefusal-1 TOOL-aSingleRefusal-2 TOOL-aSingleRefusal-3 TOOL-aSingleRefusal-5 TOOL-aSingleRefusal-7 |
| [2026-12-24-build-TOOL-aSingleRefusal-4-deviation-1.md](../build/2026-12-24-build-TOOL-aSingleRefusal-4-deviation-1.md) | deviation | — |
| [2026-12-24-build-TOOL-aSingleRefusal-4-widen-4.md](../build/2026-12-24-build-TOOL-aSingleRefusal-4-widen-4.md) | widen | — |
| [2026-12-24-prompt-TOOL-aSingleRefusal-4-1-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-aSingleRefusal-4-1-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-aSingleRefusal-4-2-builder.md](../prompts/2026-12-24-prompt-TOOL-aSingleRefusal-4-2-builder.md) | log | — |
| [2026-12-24-review-TOOL-aSingleRefusal-3-closing-diff-round2.md](../reviews/2026-12-24-review-TOOL-aSingleRefusal-3-closing-diff-round2.md) | diff-review | TOOL-aSingleRefusal-3 |

<!-- /gen:spec-records -->

## 1. Goal

A limits check that crashes at the push says that it did not run, and no longer refuses the push as a breach. The rules that
the first two units left without a failing case get one each, and the policy texts say what the render switch turns on.

This answers M1 to M5 and L1 to L5 of `2026-12-24-review-TOOL-aSingleRefusal-1-closing-diff-round1`:

| Finding | Ids | Scope item |
|---|---|---|
| M1 | 3, 13 | S1 |
| M2 | 6 | S3 |
| M3 | 7 | S4 |
| M4 | 8 | S5 |
| M5 | 9 | S6 |
| L1 | 1 | S7 |
| L2 | 5 | S8 |
| L3 | 10 | S9 |
| L4 | 11 | S10 |
| L5 | 14 | S11 |

S12, S13 and S14 answer what the build of `TOOL-aSingleRefusal-3`, commit `3b37e84bba`, turned up.

## 2. Scope (IN)

- **S1** — `.githooks/pre-push` refuses on exit 1 of `--red-fix-limits` only beside a line that opens with
  `routed-commits FAILED`. Any other exit but 0 prints the check's output and the line that says the limits were not checked.
  Observed by AC1.
- **S3** — An arm fails when the listing no longer leaves out the fixes that are already published. Observed by AC3.
- **S4** — The hook's suite takes the map leg's refusal line from `tools/codebase-map/test_codebase_map.py`, and a change of
  that file selects the suite. The two files that unit 3 hands over select it too. Observed by AC4.
- **S5** — An arm for a plain commit shows that the map's render declines over an unstaged change and over a new file.
  Observed by AC5.
- **S6** — Arms show that a failing leg with no refusal line is listed, that an entry joins at most three lines, and that it
  is cut at 300 characters. Observed by AC6.
- **S7** — The listing at the push pins `log.showSignature=false`. Observed by AC7.
- **S8** — A passing test's line ends the entry before it and is never joined to it. Observed by AC6.
- **S9** — Every reason the hook can give for a render that did not happen has an arm. Observed by AC5.
- **S10** — An arm counts the runs of each leg, on a clean commit and after a render. Observed by AC8.
- **S11** — The catalogue and `help/policy.md` name the codebase map beside the build index, and both readers of
  `memory.staged-render`. Observed by AC9.
- **S12** — An arm with the real join fails when `join red-fix --staged` in `.githooks/pre-commit` loses the index git
  handed the hook. Observed by AC10.
- **S13** — Two comments of `tools/memory-tree/gen_build_index.py` say when `GIT_INDEX_FILE` is kept. No code of that file
  moves. Observed by AC11.
- **S14** — The four arms of unit 3 ask the generator fewer times and show the same. The budget of the
  `branch-guard self-test` leg follows a reading of the whole suite, by the rule its file gives. Its ceiling does not move
  while the reading is at most half of it. Observed by AC12 and AC13.

## 3. Non-goals (OUT)

- A catch-all in the `main` of `routed_commits.py`. The imports beside it fail before `main` starts.
- An edit of `.githooks/commit-msg`. This departs from the review's fix for M1, which asks for the same rule there. Before
  this build, at `2199c446`, that hook already refused on any exit 1 of `--red-fix-message`, a crash included. The owner's
  rule for this build is that no change may weaken what a hook refuses, so a crash there goes on refusing. Nothing false is
  said: the traceback prints above the refusal, and the refusal claims no limit. The push block is new in this build, and S6
  of `TOOL-aSingleRefusal-2` promises one line and no refusal there.
- A test in the push loop that each word is a sha. With S7 git prints nothing else, so the test could not fail.
- Any change to what a check refuses, or to the four limits.
- A check that a policy summary names every reader. The review sends that to the bug-class list.
- Code of `tools/memory-tree/gen_build_index.py`. Spec 1 bars an edit of that file, and its bar is about unit 1. This unit
  changes two comments there and nothing else.
- A budget or a ceiling moved from a reading of a loaded machine, or before the arms are cut.
- A suite run whole by the builder. Each new arm runs by itself, and the main loop takes the one reading of S14.

No state of L3 is cut. Each one took one or two lines on the suite's own fixture.

### Edges

- **consumes-from** `TOOL-aSingleRefusal-3` — the entries for `tree_lib.py` and `gen_build_index.py` in the guard of the
  `branch-guard self-test` leg.

## 4. Design

### Current code

| Fact | Where |
|---|---|
| Exit 1 of the limits verb refuses the push, whatever it printed | `.githooks/pre-push@98894d38:1065` |
| Each finding of the limits verb prints on a line that opens with `routed-commits FAILED` | `tools/memory-tree/routed_commits.py@fa3d365d:2366` |
| The kit's modules are imported before `main` runs | `tools/memory-tree/routed_commits.py@fa3d365d:166` |
| The listing does not pin the signature setting, and the kit's own reader does | `.githooks/pre-push@98894d38:1055` |
| An entry joins up to three lines and is cut at 300 characters | `.githooks/pre-commit@16f2b4c4:86` |
| The map leg prints `FAIL` and the function's name | `tools/codebase-map/test_codebase_map.py@64c9f798:364` |
| The suite types that name in its stand-in and in `map_entry` | `.githooks/pre-commit.test.sh@d572b37e:536` |

### M1, the push

The three branches of the block become:

```bash
        case $_rl_rc:$'\n'${_rl_out//$'\r'/} in
          0:*) ;;
          1:*$'\n''routed-commits FAILED'*) printf '%s\n' "${_rl_out//$'\r'/}" >&2; _rl_bad=1 ;;
          *) printf '%s\n' "${_rl_out//$'\r'/}" >&2
             echo "pre-push: the red-fix limits were NOT checked for ${_rl_s:0:8} (exit $_rl_rc); the bar still grades it." >&2 ;;
        esac
```

An exit 2 now shows its reason above that line. Before, the reason was dropped.

### A finding whose line is not recognised

It does not refuse. Its output is printed whole, and the next line says that the limits were not checked. Three things keep a
real refusal from ending there:

- The opening is one constant and one word in the script, and every exit 1 of the verb prints it. That was read in the
  code.
- The refusing arms of the push suite run the real script. A reworded finding makes them fail, and does not make them pass.
- The bar of a push to the default branch grades the whole range again and reads no waiver.

A push to another branch whose check crashed publishes the fix with that line and no grade. An exit 2 does the same today.
The push that carries it to the default branch is then the first to refuse it.

### L1 and L2

- L1: `git log --stdin` in the listing becomes `git -c log.showSignature=false log --stdin`. Probed in a scratch repository
  on 2026-12-24: with the setting on, the unpinned form prints the signer's words before the sha, and the pinned form prints
  the sha alone.
- L2: `add_refused_gate` gains the case `"ok   "*) open=0 ;;` before the one that joins. Probed on the suite's fixture on
  2026-12-24: the entry that ended in the name of a passing test ends at its own line.

### M3, the line and the guard

The suite reads the opening of `print(f"FAIL {fn.__name__}` out of the tracked map test and puts
`test_generated_artifacts_are_fresh` in it, once `def test_generated_artifacts_are_fresh` is found there. Either absent ends
the suite with exit 2. The stand-in's line and `map_entry` both take the result, as `fail_tpl` does for the hygiene line.

The guard of `branch-guard self-test` gains three entries: the map test, and the two files unit 3 names. The review names
`tools/gate-legs.json` for this. That file is rendered, and its source is the `[[exempt_leg]]` row of
`tools/govkit/registry.toml`. So the row is edited there and `python tools/run-gates/leg_factory.py --write` renders the
manifest.

### The arms and what turns each red

| Finding | Arm | Suite | Staged break |
|---|---|---|---|
| M1 | A script that only raises `ImportError('x')`: the push lands and prints one line that the limits were not checked | `.githooks/pre-push.test.sh` | the branch for exit 1 loses the test of the line |
| M2 | A fix over a limit is landed on the fixture's main with `--no-verify`, below every pushed commit | `.githooks/pre-push.test.sh` | `--not --remotes` cut from the listing |
| M3 | The derived line and `map_entry` | `.githooks/pre-commit.test.sh` | the function renamed in a scratch copy of the map test |
| M4 | A plain commit beside an unstaged change, and beside a new file | `.githooks/pre-commit.test.sh` | the check of the work tree skipped where `partial` is empty |
| M5 | The runner prints `pre-commit: other FAILED (rc 1)` for a leg with no refusal line, and the list counts and shows it | `.githooks/pre-commit.test.sh` | that case cut from `add_refused_gate` |
| M5 | A `FAIL` line with four lines after it: the third is in the entry and the fourth is not | `.githooks/pre-commit.test.sh` | the count of joined lines never falls |
| M5 | Another `FAIL` line longer than 300 characters: the entry holds 300 | `.githooks/pre-commit.test.sh` | the cut removed |
| L1 | With `log.showSignature=true`, a pushed fix with a `gpgsig` header prints no line that it was not checked | `.githooks/pre-push.test.sh` | the pin cut |
| L2 | `ok   test_between` stands between two `FAIL` blocks, and the entries are compared whole | `.githooks/pre-commit.test.sh` | the new case cut |
| L3 | Five states, below | `.githooks/pre-commit.test.sh` | the reason of that branch replaced by another's |
| L4 | Each stand-in adds one letter to a file for each run | `.githooks/pre-commit.test.sh` | the second grading made unconditional |

Points the fixtures need:

- M2: the landed fix leaves other bytes in the four files than the over-limit arm writes, or that arm changes nothing.
- M1: each arm at the push needs a fix that is not published yet, because the arm before it lands its own.
- L1: `gpg.program` names a stub that prints one line, so no arm starts a signer or makes a key ring. The commit object is
  written by `git hash-object -t commit -w`.
- L4: the file is `.git/runs`. The review asks for an ignored file, and inside `.git` it needs no ignore rule. A clean commit
  gives `dh`, and a commit whose map and index are both stale gives `ddhh`.

### The five states of L3

They join the loop of declined renders. Each asserts the reason under the stale check's entry, and that nothing rendered is
left behind.

| State | How it is made | Reason |
|---|---|---|
| The renderer moves nothing | `gen_map.py` only prints | `the renderer moved nothing under memory/` |
| No map renderer | `gen_map.py` is taken out of the fixture | `no gen_map.py resolves` |
| No index renderer | `gen_build_index.py` is taken out of the fixture | `no gen_build_index.py resolves` |
| No python | `vendor/resolve-python.sh` is taken out, with the map and the index both stale | `no python launcher resolves`, once under each entry |
| The add is refused | `.git/index.lock.lock` exists before a commit given paths | `exit 128` |

All five, the two of M4 and the three of M5 were tried on the fixture against the shipped hook on 2026-12-24. Each gave the
answer its arm asserts.

### L5, the texts

| Text | New wording |
|---|---|
| `summary` of `memory.staged-render` | `Whether the pre-commit hook renders and stages a stale codebase map or build index: on, or off, the commit then refused as before.` |
| `purpose` of the `memory` namespace | `How the memory tree's generated records are kept, such as whether the pre-commit hook renders and stages the codebase map and the build index.` |
| The key's row in `help/policy.md` | `memory.staged-render`, which the pre-commit hook and the build-index generator's `--write-staged` read |

`help/red-fix-lane.md` also says in one clause that a check that crashes is one that could not grade.

A change of the catalogue leaves `.governance/policy.json` stale, because the mirror holds the catalogue's blob id. The commit
hook admits a mirror that equals its render at `HEAD`, and only without the catalogue beside it. So the unit makes a second
commit, of `python tools/policy/policy.py mirror --write` and nothing else. The fingerprint in `help/commit-render.md` hashes
the key's allowed values and default, so it does not move.

### S12, the join

The hook gives `GOV_HOOK_INDEX` and `with_hook_index` to the join (`.githooks/pre-commit@44908038:483`), and no arm fails
without them. The arm stands on the fixture of unit 3's arms, after them, so it builds no repository of its own:

1. A commit with `--no-verify` changes `other.txt` and carries `Red-fix: leg one`.
2. `build_records.py new red-fix` writes the record of that commit, and `git add` stages it.
3. `git commit -- other.txt` then names no memory path, so the hook asks the join and not the hygiene leg.

The index this commit holds has no record, so it is refused with the `J1` line that names the fix and its leg. `HEAD` does not
move. The staged break takes the prefix and `with_hook_index` from that one line. The join then finds the staged record and
the commit lands. Both outcomes were seen on the fixture on 2026-12-24, and the arm took 15 s on the loaded machine (PINNED
2026-12-24, node a).

### S13, the comments

| Where | New wording |
|---|---|
| in `check_staged_render`, `tools/memory-tree/gen_build_index.py@e4d9ed8c:1445` | "`_build_git_env()` drops GIT_INDEX_FILE, because an inherited pointer names a different tree, unless GOV_HOOK_INDEX names the same path" |
| before the final add, `tools/memory-tree/gen_build_index.py@e4d9ed8c:4471` | "`run()` drops GIT_INDEX_FILE unless GOV_HOOK_INDEX names the same path" |

The rest of each comment stays, and no line break stands inside `unless GOV_HOOK_INDEX`. The code under both puts the
variable back by hand, which is still right without the opt-in.

### S14, the time of the suite

**When the leg runs.** `branch-guard self-test` is in the chunk `selftests`, which the runner holds at every bar unless
`GATE_SELFTESTS` asks for it (`tools/run-gates/run-gates.sh#derive_hold_source`). The policy key `verdict.held` reads its
default, `on-demand`, so the push holds it too. Its time costs no push. It costs whoever asks for the held legs.

**The arms first.** One run of the generator starts 26 git processes on this fixture. It took 16 to 24 s (PINNED
2026-12-24, node a, loaded). The four arms start it 12 times. Three changes bring that to 9:

- The two full `--check` runs after the commits of AC1 go. The hook's second grading has asked the same question of the
  commit. `git status --short` printing nothing then shows that the index git keeps holds the same.
- AC2 starts from the commit that AC1 made by path. The record and the README that names it are staged from the commit before,
  and only the README is given to `git commit`. No render is needed to make that state.
- AC3 goes on from there: the README without the name, one line of prose, and the record still staged.

The breaks that unit 3 staged still turn those arms red, as seen on the fixture on 2026-12-24. The arms now share a state, so
a failing AC1 can take the later ones with it. Two cheaper shapes were tried or read and give nothing: cached bytecode
does not change the time of a run, and the copy of the modules is one `cp`.

**The two numbers.** Each file states its own rule:

| Number | Now | Rule | What this unit does |
|---|---|---|---|
| Budget, in `tools/run-gates/selftest-budgets.txt` | 60 s (PINNED 2026-12-24) | the worst reading x1.5, and at least 60 s | rewrites the row from the reading below: 1.5 times it, or 60 if that is more. The row's text names the reading |
| Ceiling, in `tools/govkit/registry.toml` | 300 s (PINNED 2026-12-24) | the worst reading plus the larger of 120 s and the reading (`tools/run-gates/ceiling-margin.txt`) | nothing up to a reading of 150 s, half the ceiling, which still clears it |

**The reading.** The main loop takes it once, after the last arm of this unit and before the unit's commit. It runs the leg
alone by its own argv, with no other gate work on the machine. The old readings are no base for it. They are 20 s (PINNED
2026-09-07) in the budget's row and 28.6 s (PINNED 2026-09-24) in `tools/run-gates/ceiling-evidence.txt`. Both are older
than the arms of this build.

- Above half the ceiling, the reading first goes into the evidence file by `derive-ceilings.py --write --observed`, with
  its `--how`. The ceiling then becomes the reading plus its headroom, in the registry row, and the manifest is rendered from it.
- Where the machine is never free, neither number moves. The budget's row says that its reading is owed, and the close names
  it. A budget file's own header says to read a breach again on a quiet machine before believing it.

### Inventory

No function, file or key is minted.

### Rollout

Live at the merge, with no switch. S1 turns a refusal into a line only where nothing was graded. The lander mints the
versions of the kits whose files moved.

### Files touched (estimate)

- `.githooks/pre-push`
- `.githooks/pre-push.test.sh`
- `.githooks/pre-commit`
- `.githooks/pre-commit.test.sh`
- `tools/govkit/registry.toml`
- `tools/gate-legs.json`
- `tools/run-gates/selftest-budgets.txt`
- `tools/memory-tree/gen_build_index.py`
- `tools/policy/catalogue.toml`
- `.governance/policy.json`
- `help/policy.md`
- `help/red-fix-lane.md`
- `memory/project/shell-role.txt`

`memory/project/shell-role.txt` takes the grown rows through `ratchet.py widen`. The unit's first commit also carries the
widen record that verb writes, the deviation record that section 9 names, the index files the generator renders over both,
and the re-stamp of the kickoff manifest.

### Alternatives rejected

- **Raise the budget by a guess for the new arms.** The file asks for a reading, and the last one is older than this build.
- **Move unit 3's arms to a leg of their own.** It would be held as this one is, and cost a second fixture.
- **Read a traceback as the sign of a crash.** A crash has many shapes, and a finding has one opening.
- **A new exit for a finding.** Other callers and the help page read exit 1.
- **One arm that reads every reason out of the hook.** It would show that a reason is typed, and not that it is reached.

## 5. Production-readiness checklist

- security — A crash lets a push through that unit 2 refuses. It is printed, and the default branch's bar still grades.
- perf / scale — No process is added to a commit or a push. L1 takes away one start for each stray word.
- error / empty / loading states — A crash, an exit 2, an empty output and an unrecognised finding are named in section 4.
- observability — The output of a check that did not grade is now printed at the push.
- risks — A reworded finding would stop refusing. The arms with the real script fail on that change.
- testing — New arms in two suites, each seen to fail on its own staged break. The suite of the commit hook is timed once.
- migration — N/A: no stored shape changes.
- user docs — `help/policy.md` and `help/red-fix-lane.md`.

## 6. Acceptance criteria

The clone is a scratch clone with the changed hooks and kits and a bare repository as its remote.

- **AC1** — When `routed_commits.py` in the clone only raises `ImportError('x')` and a branch with a `Red-fix:` commit is
  pushed, `git push` lands. The output holds the traceback and one `red-fix limits were NOT checked` line. With the real
  script, the push of a fix over a limit is still refused, and `git ls-remote` shows the branch absent.
  Red when: exit 1 alone refuses, or the finding's opening is not found in the real output.
- **AC3** — When the clone's main holds a published fix over a limit and a branch with one clean commit on it is pushed, the
  push lands. A tracing `python` first on `PATH` shows no start of `routed_commits.py`.
  Red when: `--not --remotes` is cut from the listing.
- **AC4** — When `test_generated_artifacts_are_fresh` is renamed in a scratch copy of `test_codebase_map.py`, the lines that
  derive the stand-in's text from that copy end with exit 2. `git grep -c "codebase-map/test_codebase_map.py" --
  tools/govkit/registry.toml tools/gate-legs.json` counts one line more in each file than at `073584a427`, and
  a second `python tools/run-gates/leg_factory.py --write` leaves `git status --short` as it was.
  Red when: the name is typed in the suite, or the manifest was edited without the registry.
- **AC5** — When `git commit` runs in the fixture in each of the five states of L3 and the two of M4, it exits 1. The line
  under the stale check's entry holds the state's reason, and the map file is as it was.
  Red when: a branch gives no reason, or a plain commit renders over a file it does not hold.
- **AC6** — When the runner prints the lines of M5 and L2, the list counts every `FAIL` line and the `other FAILED (rc 1)`
  line. No entry holds `ok   test_between`, the third detail line is in its entry, the fourth is not, and the long entry holds
  300 characters.
  Red when: any one of the four branches is cut.
- **AC7** — When `log.showSignature` is `true` and a fix inside the limits with a `gpgsig` header is pushed, `git push` lands
  and prints no line that holds `NOT checked for`.
  Red when: the pin is cut.
- **AC8** — When a clean commit that adds a memory file runs in the fixture, `.git/runs` holds one line for each leg. After a
  commit that renders the map and the index, it holds two for each.
  Red when: the second grading runs on a clean commit.
- **AC9** — When `python tools/policy/policy.py mirror --write` runs again after the second commit, `git status --short`
  shows no change of `.governance/policy.json`.
  `grep -c "codebase map" tools/policy/catalogue.toml` counts two lines more than at `073584a427`, and the row of
  `memory.staged-render` in `help/policy.md` names the pre-commit hook.
  Red when: the catalogue is committed without the mirror, or one of the two texts is left.
- **AC10** — When a red-fix record is staged and `git commit -- other.txt` does not name it, the commit is refused with a line
  that holds `J1`, the fix's first eight characters and `leg one`. `git rev-parse HEAD` is unchanged.
  Red when: `GOV_HOOK_INDEX` and `with_hook_index` are cut from the join's line.
- **AC11** — When `ast.dump` reads `gen_build_index.py` at `3b37e84bba` and after this unit, the two results are equal, and
  `grep -c "unless GOV_HOOK_INDEX" tools/memory-tree/gen_build_index.py` prints 2.
  Red when: a line of code moved, or one comment still says that the variable is always dropped.
- **AC12** — When the block of unit 3's four arms runs by itself, a tracing `python` first on `PATH` shows 9 starts of
  `gen_build_index.py`, and each arm prints its `ok` line. With the two lines of `tree_lib.py` cut, the arms of AC1 and AC3
  of `TOOL-aSingleRefusal-3` fail. With the prefix cut from the hygiene leg, all four fail.
  Red when: an arm got cheaper by no longer asking the generator.
- **AC13** — When `grep "^branch-guard self-test" tools/run-gates/selftest-budgets.txt` prints the row, its number is the
  larger of 60 and 1.5 times the reading its text names, with the reading's date and node. The
  `ceiling` of the leg in `tools/gate-legs.json` is at least that reading plus the larger of 120 and the reading.
  Red when: a number moved with no reading beside it, or the ceiling moved for a reading of half its value or less.

## 7. Gates

The bar runs once, at the end of the build. The pass legs run after this unit. No suite runs whole.

These suites stay owed. Each is held at the bar and runs only when `GATE_SELFTESTS` asks: branch-guard self-test, pre-push
self-test, policy fixtures, govkit selftest, run-gates canary, build-index selftest and tier2-review self-test. The main loop
runs the first one once, for the reading of S14.

`memory hygiene` · `lexicon naming predicates` · `codebase-map coverage + freshness` · `branch-guard self-test` · `pre-push self-test` · `policy check` · `docs` · `policy fixtures` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `adopt instructions selftest` · `run-gates gov canary` · `run-gates canary` · `measure-legs selftest` · `recall floor` · `recall floor arms` · `build-index selftest` · `tier2-review self-test` · `leg ceilings clear their evidenced maximum`

New arm: .githooks/pre-push.test.sh · covers AC1 AC3 AC7 · a script that raises, a published fix below every push, and a signed fix with a stub signer; staged by the test of the line cut, by `--not --remotes` cut, and by the pin cut · none
New arm: .githooks/pre-commit.test.sh · covers AC4 AC5 AC6 AC8 AC10 AC12 · the derived map line, seven states, the list's four branches, the run count, the join over a record the commit leaves out, and unit 3's arms with fewer runs; staged by each break of section 4 · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-24 · initial draft, from M1 to M5 and L1 to L5 of
  `2026-12-24-review-TOOL-aSingleRefusal-1-closing-diff-round1`.
- rev-2 · 2026-12-24 · §2 S12 to S14 · §3 · §4 · AC10 to AC13 · §7 · three items that the build of `TOOL-aSingleRefusal-3`
  turned up: an arm for the join under the handed index, two comments that its opt-in made false, and the time of the hook's
  suite. §7 also says that the owed suites are held at the bar.
- rev-3 · 2026-12-24 · §4 Files touched · fold: the records that the unit's first commit also carries, per
  `2026-12-24-build-TOOL-aSingleRefusal-4-deviation-1`; no design change.

## 10. Reuse audit

No scout record of this build exists. The seams were read in the code:

- The not-checked line of `.githooks/pre-push`, unchanged.
- `fail_tpl` in the hook's suite, the precedent for a stand-in line taken from its producer.
- `init_refusal_repo`, `run_form_commit`, `check_reason_line` and the loop of declined renders, for L3, L4, M4 and M5.
- `run_ss_push` and the fixture of the limits block in the push suite.
- The pin of `log.showSignature` in `routed_commits.py`.
- `leg_factory.py --write`, which renders the manifest from the registry.

No existing seam fits the reading of an exit 1 beside its finding line: no hook
tests for that line today, so the test is written in the push block.

`gotchas.py --for-paths` over the touched files selects `two-answers-to-one-question`, answered by the derived line of M3. It
selects `held-suite-guard-misses-a-sibling-kit`, answered by the guard entries, and `fixture-passes-by-finding-nothing`,
answered by the published fix of M2. It selects `budget-row-not-remeasured-after-added-arms`: S14 reads the
time of the hook's suite, and the close that of the push suite. It selects `a-spelling-change-strands-its-readers`: no finding line is reworded.

Recall terms used: GIT_INDEX_FILE GIT_ENV_LEAKS handed-index next-index partial-commit opt-in run_git _build_git_env staged-listing false-stale render-key hook-index red-fix-limits
