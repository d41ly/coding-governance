# TOOL-dSettledFork-3 — at item none, the actions.free arm admits a red fix and the run's own records

**Status:** CLOSED · rev-2 · 2026-12-20 · node d · Tier-2 · base 21816741 · streams tooling · order 1

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-20-build-TOOL-dSettledFork-1-reuse-scout.md](../build/2026-12-20-build-TOOL-dSettledFork-1-reuse-scout.md) | research | TOOL-dSettledFork-1 TOOL-dSettledFork-2 TOOL-dSettledFork-4 TOOL-dSettledFork-5 TOOL-dSettledFork-6 |
| [2026-12-20-build-TOOL-dSettledFork-3-1-acceptance-ledger.md](../build/2026-12-20-build-TOOL-dSettledFork-3-1-acceptance-ledger.md) | log | — |
| [2026-12-20-build-TOOL-dSettledFork-3-deviation-1.md](../build/2026-12-20-build-TOOL-dSettledFork-3-deviation-1.md) | deviation | — |
| [2026-12-20-build-TOOL-dSettledFork-3-deviation-2.md](../build/2026-12-20-build-TOOL-dSettledFork-3-deviation-2.md) | deviation | — |
| [2026-12-20-build-TOOL-dSettledFork-3-red-fix-1.md](../build/2026-12-20-build-TOOL-dSettledFork-3-red-fix-1.md) | red-fix | — |
| [2026-12-20-build-TOOL-dSettledFork-3-widen-1.md](../build/2026-12-20-build-TOOL-dSettledFork-3-widen-1.md) | widen | — |
| [2026-12-20-build-TOOL-dSettledFork-3-widen-2.md](../build/2026-12-20-build-TOOL-dSettledFork-3-widen-2.md) | widen | — |
| [2026-12-21-build-TOOL-dSettledFork-1-agent-ledger.md](../build/2026-12-21-build-TOOL-dSettledFork-1-agent-ledger.md) | log | TOOL-dSettledFork-1 TOOL-dSettledFork-2 TOOL-dSettledFork-4 TOOL-dSettledFork-5 TOOL-dSettledFork-6 TOOL-dSettledFork-7 TOOL-dSettledFork-8 |
| [2026-12-21-build-TOOL-dSettledFork-1-runlog-cc1e3ce7.md](../build/2026-12-21-build-TOOL-dSettledFork-1-runlog-cc1e3ce7.md) | log | TOOL-dSettledFork-1 TOOL-dSettledFork-2 TOOL-dSettledFork-4 TOOL-dSettledFork-5 TOOL-dSettledFork-6 TOOL-dSettledFork-7 TOOL-dSettledFork-8 |
| [2026-12-20-prompt-TOOL-dSettledFork-1-brief.md](../prompts/2026-12-20-prompt-TOOL-dSettledFork-1-brief.md) | research | TOOL-dSettledFork-1 TOOL-dSettledFork-2 TOOL-dSettledFork-4 TOOL-dSettledFork-5 TOOL-dSettledFork-6 |
| [2026-12-20-prompt-TOOL-dSettledFork-3-spec-brief.md](../prompts/2026-12-20-prompt-TOOL-dSettledFork-3-spec-brief.md) | research | — |
| [2026-12-21-prompt-TOOL-dSettledFork-3-fold.md](../prompts/2026-12-21-prompt-TOOL-dSettledFork-3-fold.md) | research | — |
| [2026-12-21-review-TOOL-dSettledFork-1-closing-diff-round1.md](../reviews/2026-12-21-review-TOOL-dSettledFork-1-closing-diff-round1.md) | diff-review | TOOL-dSettledFork-1 TOOL-dSettledFork-2 TOOL-dSettledFork-4 TOOL-dSettledFork-5 TOOL-dSettledFork-6 |

<!-- /gen:spec-records -->

## 1. Goal

While a session's card reads `item — none`, the hooks refuse every write and every commit. A run that
has handed off, or whose position names no item, so cannot fix the red landing bar it is waiting on,
nor commit the record that says why it stopped. This unit lets such a session do those two things and
nothing more: a red fix, by the red-fix lane's own test, and the records of the build its card routes.

## 2. Scope (IN)

- **S1** — The lane's one reading, the open reds, the role index and the key, moves out of `checkRouted`
  into a function both arms call. Observed by AC1 and AC2.
- **S2** — Under `read-only-probes` and `item — none`, `checkFreeAction` admits a `write` or a `commit`
  every path of which an admitted route covers, as §4 "The two routes" states. Observed by AC1, AC3 and AC4.
- **S3** — A commit is judged by what is staged, and one the index cannot answer for is refused with the
  remedy, as §4 "Judging a commit" states. Observed by AC4 and AC5.
- **S4** — The refusal names the two routes and what stopped this act, and an admitted act prints one
  witness line. Observed by AC1, AC2 and AC5.
- **S5** — Everything else keeps its reading: an item in flight, a read, a push, a spawn, and the values
  `item-reads-only` and `recorded-anything`. Observed by AC6.
- **S6** — New cases in `tools/hooks/actions-free.fixture.sh` and their rows in the hook's suite. Observed
  by AC1 to AC6, which run the cases.
- **S7** — The docs: `help/orientation-card.md`, `help/red-fix-lane.md`, `tools/hooks/README.md` and the
  evaluation order in the hook's own comments. Observed by AC7.
- **S8** — The codebase map's `memory/map/generated/symbols.json`, re-rendered. Observed by AC7.

## 3. Non-goals (OUT)

- A push and an agent spawn stay refused at `item — none`. A run that must publish its branch there uses the
  lander, or an item. The ask TOOL-dBlankedReceipt-3 also asks that the refusal name a stale remote tip,
  which this unit does not do.
- No edit under `tools/unattended/`, `tools/loop/`, `tools/roles/` or `tools/policy/`, or of `help/loop.md`.
  Rule 9 of the spawn guard reads the same function and only for a spawn, whose answer does not move.
- No change to the write gate's order, the lane's predicate, its key, its four limits or the commit grader.
- The policy key keeps its values, its default and its catalogue row.
- A command whose only write target is a device, such as a read ending `2>/dev/null`, stays class `write`
  and refused at `item — none`, as at BASE. It is a misread of the class, left to an ask of its own.
- No kit version constant moves: the lander mints each kit's bump.

### Edges

- **hands-off** `TOOL-dSettledFork-6` — the two acts admitted at `item — none`, which the end-to-end fixture makes
  through the hook.

## 4. Design

### Where it stands today

`tools/hooks/scratch-guard.js#checkFreeAction` reads the card file's `item —` line, then the key, and under
`read-only-probes` admits class `read` alone. `#checkRouted` holds the red-fix lane in an inner closure:
it finds the worktree's own git directory, reads `#readOpenReds`, the role index and `#checkRoleGoverned`,
asks `#checkRedLane` once with the lane taken as on, and reads the key `bar.inline-red-fixes` only where
that admitted. So at `item — none` the write gate admits a red fix and the next arm refuses it.

### The lane, read once

The closure's reading becomes `readRedLane(hit, agentType)`, `hit` the `#resolveToplevel` answer of the tree.
It returns `{ admit, why }`: `admit` is `#checkRedLane`'s witness or null, and `why` the one line a refused or
unknown key owes. The order inside is unchanged, files before the key. `checkRouted` calls it on a refusal and
composes the same texts it composes now, so its output does not move by a byte. `checkFreeAction` calls the
same function with the payload's `agent_type`, so the two arms cannot answer differently. A role agent that
may not write the product gets no lane here either.

### The two routes

Reached only under `read-only-probes`, at `item — none`, for class `write` or `commit`. Nothing here runs for a
read, for an item in flight or under another value. `checkFreeRoutes` collects the act's paths:

- for a write tool, its `file_path` or `notebook_path`;
- for a shell command, each `#scanWriteTargets` target, device names dropped;
- for a command that also commits, those targets and the staged paths both, so it is judged on each.

Each write target is placed by `#resolveTargetPlace` against the payload's `cwd`, home spellings expanded. A
target holding a `$` or a backtick cannot be placed, nor can a relative one in a command that changes
directory or whose payload carries no `cwd`. An act with no path to judge is refused, so an empty list never
admits.

| The path | What covers it |
|---|---|
| below `<MEMORY_ROOT>/builds/<routed build>/` | the records route |
| a generated index, in a commit's staged set only | the records route |
| below another build's folder under `<MEMORY_ROOT>/builds/` | nothing |
| elsewhere in this tree, or in no repository at all, as a scratch log is | the lane, while it is open |
| in another repository or another worktree | nothing |
| one that cannot be placed | nothing |

Every path must be covered, or the act is refused. The lane is read once, after the paths, and only where a
path needs it. The build's name is compared with its case kept, since two folders may differ by case alone on
some hosts. `MEMORY_ROOT` is read by `#readConfKey` from the tree's `.memory-tree.conf`; with no such file or
key there is no records route.

The write gate, the role check and the scratch rules have already judged the same call by then, and this arm
overrules none of them: a spec write still needs the role that may write one.

### The generated indexes

`readGeneratedIndexes(top, memRoot)` reads the `[[generated]]` tables of the `kit.toml` beside the memory-tree
kit's `gen_build_index.py`, found by `#resolveKitDir`, and keeps the rows whose `generator` is that program.
Each `path` has `{memory_root}` filled in and covers itself and what lies below it. A row whose `when` is
`<conf>:<KEY>=<value>` counts where the tree's conf says so; a `when` of another shape, or a path still holding
a token, drops its row. No kit, or no file, is an empty list, and then only the build's own folder is covered.
The list is never typed in the hook. It is the reading `resolve_generated_indexes` of the unattended kit's
library makes, narrowed to one generator.

### Judging a commit

`scanCommitShape` reads the command's simple commands through `#scanCommandHeads`, and the index answers for the
commit only where all of these hold:

- exactly one simple command has the head `git` and the verb `commit`, behind no prefix but `time` or
  `timeout`, so `env -C`, `HOME=` and the like are not judged;
- the tree it resolves to is the card's tree. The directories `#extractCommitTarget` gives are resolved
  against the payload's `cwd` through `buildNativePath`, their case kept, and only the two toplevels are
  compared folded. `#checkOriented` folds every path first and admits with a witness where the folded path
  does not exist, which here would refuse every commit on a case-sensitive host;
- the line holds at most one `cd` and no `pushd` or other directory move beside it;
- `-C` is its only option before the verb, so a `-c` setting that would switch off a hook is not judged;
- after the verb stand only options that choose no path: `-m`, `--message`, `-F`, `--file`, `-q`, `--quiet`,
  `-v`, `--verbose`, `-s`, `--signoff`, `--no-edit`, `--trailer`, `--author`, `--date` and `--cleanup`, with their
  values. Any other word, `-a`, `--all`, `-am`, `--amend`, `--no-verify` and a pathspec among them, is not judged,
  nor is an option's value that opens an unquoted expansion, which may split into more words;
- every other `git` command on the line has the verb `status`, `diff`, `log`, `show` or `rev-parse`;
- no word outside the commit's own arguments names a `GIT_` variable at all, assigned or read.

Each of these is a way the commit could carry a path the index read does not show, or land in another tree or
under another git configuration, and §5 holds that an unread input refuses.

Otherwise it is refused with `stage first, then commit in a call of its own`. `git add` alone is class `read`, so
the staging call is admitted as it is today. Where it holds, `readStagedPaths` runs
`git diff --cached --name-only --no-renames --ignore-submodules=none -z` in the tree, under the time bound `#readOpenReds` gives its own
git calls, and each path is judged by the table. Both sides of a rename are listed. A failed read or an empty
list refuses.

This holds for the lane too: a red fix committed with `-a` is refused, and the same fix staged first is admitted.

### What it prints

An admitted act prints one line, naming the route or both:

```text
scratch-guard: actions.free admits this Edit write at item — none — open red leg(s): <leg>; its commit owes a `Red-fix: <leg>` trailer beside `Pass: none`
scratch-guard: actions.free admits this Bash commit at item — none — the records of <build>
```

A refused one keeps its two lines and adds two. They come before the `NOTE —` line and the card preconditions
a refused commit ends with:

```text
Two acts are admitted at item — none: a red fix, while a leg is recorded red on this branch, and the records of <build>, below <MEMORY_ROOT>/builds/<build>/.
This one is neither: <the first path no route covers and why, or what keeps the commit from being judged>.
```

Where the lane's key did not read, its line takes the place of the plain reason. The refusals of a push, a spawn
and a read do not change, so the spawn guard's text does not either.

### A HELD run

Read at BASE: nothing else refuses a fix after `--handoff`, and the fix keeps the hand-off valid.

- `gate-guard.js` judges gates and questions, never a write or a commit. The pre-commit hook reads no phase. The
  driver's `--check-commit`, which the commit-msg hook runs, refuses for an open dispatched pass, and a fix
  commit carries `Pass: none`.
- `read_landing_commit` finds a hand-off by the last commit that touched its `RUN.md`. A red-fix commit does not
  touch it, so the hand-off's commit stands, and `--settle` reads LANDED once the branch lands. A later commit of
  the record itself moves that commit forward on the same branch, and the same landing carries it.
- The recipe names the branch, not a commit, so the landing takes the fix with it, and the lander grades the new
  tip. `--resume` compares the remote's tip with HEAD and accepts an ancestor, which the old tip is.

What nothing re-asks is whether a fix made after the hand-off has its record seen green: the driver reads that
at the close alone. The landing bar runs the leg, or names it held.

### Inventory

| Identifier | Kind | Where |
|---|---|---|
| `readRedLane` | function: the lane's one reading | `tools/hooks/scratch-guard.js` |
| `checkFreeRoutes` | function: the two routes over one act | the hook |
| `readGeneratedIndexes` | function: the declared indexes of one generator | the hook |
| `scanCommitShape` | function: whether the index answers for a commit | the hook |
| `readStagedPaths` | function: the staged paths | the hook |
| `lane-open`, `lane-shut`, `records-write`, `records-commit`, `commit-stages`, `routes-values` | fixture cases | `tools/hooks/actions-free.fixture.sh` |

### What it does not check

- That a write under the lane fixes the red, or that its commit carries the `Red-fix:` trailer. The lane itself
  does not ask the first, and the commit grader asks the second.
- What a script the command runs writes or stages. The class reads the command as text, as at BASE, so a
  generator that writes an index is a read here.
- That a record is true. The records route bounds where the act lands and nothing about what it says.
- Another build's page that a regeneration moved, such as a parent's list of child builds. That commit is refused
  and needs an item.

### Files touched (estimate)

- `tools/hooks/scratch-guard.js`
- `tools/hooks/actions-free.fixture.sh`
- `tools/hooks/scratch-guard.test.sh`
- `tools/hooks/README.md`
- `help/orientation-card.md`
- `help/red-fix-lane.md`
- `memory/map/generated/symbols.json`, written by the codebase-map kit's generator, its `--write`
- `memory/project/shell-role.txt`, the row of the suite where the pass grows it; a raise is a widen the main loop
  records at the close

### Alternatives rejected

- A fourth value of `actions.free`. The stop is a defect of the default, and a key the owner must turn leaves every
  unattended run where it is.
- Reading the run's phase and admitting only a HELD run. A stale remote tip reaches `item — none` in a working
  phase too, and the hook would parse a record any session can write.
- Judging `git commit -a` by asking git what it would stage. The answer can move before the commit runs, and the
  remedy costs one call.

## 5. Production-readiness checklist

- security — this widens what an agent may do at `item — none`, by two acts. Each path is judged and an unread one
  refuses; the lane's own test is reused; a hook bypass, another build's records, another tree and a push stay
  refused. The records route reaches `RUN.md`, which an agent at any item can already write.
- perf / scale — nothing new runs on a read or at an item. At `item — none` a write reads one conf; a commit adds
  one git call and one descriptor; the lane's git calls and key read run only where a path needs them and a red
  row stands.
- error / empty / loading states — every unread input closes its route and leaves the refusal. A throw is the
  caller's refusal, as at BASE.
- observability — one witness line per admitted act, naming the route; the refusal says which path stopped it.
- risks — a red row left on the branch's own commits keeps the lane open until a run records the leg green. That
  bound is the lane's, unchanged.
- testing — fixture cases that feed the real hook a payload in a scratch repository, and their rows in its suite,
  which is slow and so OWED at the close.
- migration — none. A card, a ledger or a conf written before this unit is read as it was.
- user docs — `help/orientation-card.md`, `help/red-fix-lane.md` and the hooks README.

## 6. Acceptance criteria

`AF` is `bash tools/hooks/actions-free.fixture.sh --plant`. Each case builds its own scratch repository, with a card
reading `item — none` under `read-only-probes`, feeds the hook one payload per call on stdin and prints its exit
code and stderr. The builder adds the cases first and runs them over the BASE hook, which is the red reading, then
again after the change. A lane case plants a gate ledger row reading `fail` at HEAD for a leg the conf's manifest
names, and a policy stub that answers the lane key. `P` is the fixture's one product file, under its `ROUTED_PATHS`,
and `R` a record below the folder of its routed build `tFix`.

- **AC1** — When `AF lane-open` runs, the Edit of `P` and a `git commit -m` whose index holds only `P`
  both exit 0, each with a line naming the open leg; an Edit of the other build's record is refused.
  Red when: the two admitted calls exit 2, as the BASE hook answers them, or the other build's file is admitted.
- **AC2** — When `AF lane-shut` runs, the same Edit and commit exit 2 with no red row, with the row reading `ok`,
  and with the key reading `off`; and the refusal names both routes.
  Red when: a product write passes with no red open, or this arm admits what the lane refuses.
- **AC3** — When `AF records-write` runs, a Write under `memory/builds/tFix/` and a shell redirect to the same folder
  exit 0, and these exit 2: a Write under `memory/builds/tOther/`, a Write of `memory/LIVE.md`, a redirect to a path
  holding `$X`, and one command writing both `R` and `P`.
  Red when: the first two exit 2, as at BASE, or any of the others is admitted.
- **AC4** — When `AF records-commit` runs, a `git commit -m x` exits 0 with the index holding a record of `tFix`
  alone, and again with that record beside `memory/LIVE.md`, which the fixture's memory-tree descriptor declares;
  it exits 2 with a record of `tOther` staged, with `P` staged beside the record, with nothing staged, and
  for `memory/LIVE.md` where the fixture holds no such descriptor.
  Red when: the first two exit 2, as at BASE, or a path outside the records rides in with them.
- **AC5** — When `AF commit-stages` runs over an index holding only a record of `tFix`, the commands `git commit -am x`,
  `git commit -m x -- P`, `git commit --amend -m x`, `git -c core.hooksPath=/x commit -m x`,
  `git add P && git commit -m x` and `git commit -m x && git push` each exit 2, and all but the last print
  `stage first, then commit in a call of its own`.
  Red when: a commit that can carry an unjudged path, or that skips a hook, is admitted.
- **AC6** — When `AF routes-values` runs the record Write and the record commit under `item-reads-only` and
  `recorded-anything`, the first value refuses both with the BASE text and the second admits both, logging each; and
  `AF probes-none`, `AF probes-item`, `AF reads-none` and `AF anything-none` print the exit codes they print at BASE.
  Red when: a route opens under another value, or an older case's exit code moves.
- **AC7** — When `git grep -n 'Two acts are admitted at item' -- tools/hooks/scratch-guard.js tools/hooks/README.md`
  and `git grep -nE 'item — none' -- help/orientation-card.md help/red-fix-lane.md` run, every file prints a line;
  `node -e "require('./tools/hooks/scratch-guard.js')"` exits 0; and `python tools/codebase-map/gen_map.py --check`
  exits 0.
  Red when: a page still says every write and commit is refused at `item — none`, or the map lacks the new functions.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `scratch-guard self-test` · `spawn-guard self-test` · `hook destinations (every declared hook path ships)` · `docs` · `codebase-map coverage + freshness` · `recall floor` · `recall floor arms` · `hook destinations self-test` · `verifier fan-out self-test` · `review-join self-test`

The last three are named because their guards hold the hook. Every self-test here is OWED, the two guard suites being slow: the main loop starts one only on the owner's typed opt-in, and the
fixture cases of §6 are their arms' direct check.

New arm: tools/hooks/scratch-guard.test.sh · covers AC1 AC2 · the rows of `lane-open` and `lane-shut`; red with the lane read taken out of `checkFreeRoutes` · none
New arm: tools/hooks/scratch-guard.test.sh · covers AC3 AC4 AC5 AC6 · the rows of the records, staging and value cases; red with the table's other-build row admitted · none

## 8. Open questions

- **F1** — Does an open red also admit a commit the index cannot answer for, such as `git commit -a`? (a) No: stage
  first, under both routes. (b) Yes, since the lane admits any product path. Under (b) another build's records could
  ride in with a fix. RESOLVED (agent, 2026-12-20, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F2** — Which paths does the lane cover here? (a) Every path in this tree outside `<MEMORY_ROOT>/builds/`, and a file
  in no repository. (b) Product paths alone, as the write gate asks it. A red is often a page or a test, and the gate
  already admits those with no lane. RESOLVED (agent, 2026-12-20, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F3** — Are fix and record allowed in one commit? (a) Yes, each path judged on its own; the grader's limits still
  judge the commit. (b) No. This arm grades reach, not commit shape. RESOLVED (agent, 2026-12-20, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F4** — Where does the hook read the generated list? (a) The memory-tree kit's own descriptor, read in process. (b)
  The unattended kit's shell reader, which costs a spawn per commit and may not be installed. RESOLVED (agent,
  2026-12-20, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-20 · initial draft from `2026-12-20-prompt-TOOL-dSettledFork-3-spec-brief`, read against the code
  at `21816741`.
- rev-2 · 2026-12-21 · §4 Judging a commit · folds `2026-12-20-build-TOOL-dSettledFork-3-deviation-1` and
  `2026-12-20-build-TOOL-dSettledFork-3-deviation-2`: the commit shape also refuses a prefix, a second directory
  move, an unquoted expansion as a value and any `GIT_` word, the staged read keeps submodules, and the commit's
  tree is read with its case kept. No status, criterion label or criterion number moves.

## 10. Reuse audit

No existing seam fits a records route: the recall query found the stop filed twice, as TOOL-aAnsweredPark-3 and
TOOL-dBlankedReceipt-3, and no arm that admits it. Everything else is extended in place: `#checkFreeAction` of
KICK-dKeptSession-8 and its fixture; the lane of TOOL-aNimbleMend-8, `-14` and `-15`, whose reading is lifted out of its
closure rather than copied; `#scanWriteTargets`, `#resolveTargetPlace`, `#scanCommandHeads` and `#extractCommitTarget`;
and the `[[generated]]` tables that `resolve_generated_indexes` already reads. KICK-aKeptRoute-2's list still ends a
refused commit. The brief's lead that the lane is `checkRedLane` over `readOpenReds` holds, with the git directory and
the key read beside them in `checkRouted`, which is why the reading moves whole.
Recall terms used: actions.free item none read-only-probes write commit red-fix lane gate ledger records card pointer
refusal.
