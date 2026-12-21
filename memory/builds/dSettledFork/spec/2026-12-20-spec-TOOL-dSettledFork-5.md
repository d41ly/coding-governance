# TOOL-dSettledFork-5 — a granted suite run pays its held leg, and a typed refusal of slow suites binds every grant

**Status:** CLOSED · rev-2 · 2026-12-20 · node d · Tier-2 · base 21816741 · streams tooling · order 4

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-20-build-TOOL-dSettledFork-1-reuse-scout.md](../build/2026-12-20-build-TOOL-dSettledFork-1-reuse-scout.md) | research | TOOL-dSettledFork-1 TOOL-dSettledFork-2 TOOL-dSettledFork-3 TOOL-dSettledFork-4 TOOL-dSettledFork-6 |
| [2026-12-20-build-TOOL-dSettledFork-5-1-acceptance-ledger.md](../build/2026-12-20-build-TOOL-dSettledFork-5-1-acceptance-ledger.md) | log | — |
| [2026-12-20-build-TOOL-dSettledFork-5-deviation-10.md](../build/2026-12-20-build-TOOL-dSettledFork-5-deviation-10.md) | deviation | — |
| [2026-12-20-build-TOOL-dSettledFork-5-deviation-9.md](../build/2026-12-20-build-TOOL-dSettledFork-5-deviation-9.md) | deviation | — |
| [2026-12-21-build-TOOL-dSettledFork-1-agent-ledger.md](../build/2026-12-21-build-TOOL-dSettledFork-1-agent-ledger.md) | log | TOOL-dSettledFork-1 TOOL-dSettledFork-2 TOOL-dSettledFork-3 TOOL-dSettledFork-4 TOOL-dSettledFork-6 TOOL-dSettledFork-7 TOOL-dSettledFork-8 |
| [2026-12-21-build-TOOL-dSettledFork-1-runlog-cc1e3ce7.md](../build/2026-12-21-build-TOOL-dSettledFork-1-runlog-cc1e3ce7.md) | log | TOOL-dSettledFork-1 TOOL-dSettledFork-2 TOOL-dSettledFork-3 TOOL-dSettledFork-4 TOOL-dSettledFork-6 TOOL-dSettledFork-7 TOOL-dSettledFork-8 |
| [2026-12-21-build-TOOL-dSettledFork-5-red-fix-5.md](../build/2026-12-21-build-TOOL-dSettledFork-5-red-fix-5.md) | red-fix | — |
| [2026-12-21-build-TOOL-dSettledFork-5-red-fix-6.md](../build/2026-12-21-build-TOOL-dSettledFork-5-red-fix-6.md) | red-fix | — |
| [2026-12-21-build-TOOL-dSettledFork-5-red-fix-7.md](../build/2026-12-21-build-TOOL-dSettledFork-5-red-fix-7.md) | red-fix | — |
| [2026-12-21-build-TOOL-dSettledFork-5-widen-10.md](../build/2026-12-21-build-TOOL-dSettledFork-5-widen-10.md) | widen | — |
| [2026-12-21-build-TOOL-dSettledFork-5-widen-11.md](../build/2026-12-21-build-TOOL-dSettledFork-5-widen-11.md) | widen | — |
| [2026-12-21-build-TOOL-dSettledFork-5-widen-12.md](../build/2026-12-21-build-TOOL-dSettledFork-5-widen-12.md) | widen | — |
| [2026-12-21-build-TOOL-dSettledFork-5-widen-9.md](../build/2026-12-21-build-TOOL-dSettledFork-5-widen-9.md) | widen | — |
| [2026-12-20-prompt-TOOL-dSettledFork-1-brief.md](../prompts/2026-12-20-prompt-TOOL-dSettledFork-1-brief.md) | research | TOOL-dSettledFork-1 TOOL-dSettledFork-2 TOOL-dSettledFork-3 TOOL-dSettledFork-4 TOOL-dSettledFork-6 |
| [2026-12-20-prompt-TOOL-dSettledFork-5-spec-brief.md](../prompts/2026-12-20-prompt-TOOL-dSettledFork-5-spec-brief.md) | research | — |
| [2026-12-21-prompt-TOOL-dSettledFork-5-fold.md](../prompts/2026-12-21-prompt-TOOL-dSettledFork-5-fold.md) | research | — |
| [2026-12-21-review-TOOL-dSettledFork-1-closing-diff-round1.md](../reviews/2026-12-21-review-TOOL-dSettledFork-1-closing-diff-round1.md) | diff-review | TOOL-dSettledFork-1 TOOL-dSettledFork-2 TOOL-dSettledFork-3 TOOL-dSettledFork-4 TOOL-dSettledFork-6 |

<!-- /gen:spec-records -->

## 1. Goal

A red fix may name a held leg, a self-test the plain bar does not run. Today only the flagged bar
leaves the ledger row that says such a leg ran green. The unattended run may already start that one
suite under its own grant, but the run leaves no row, so the leg still reads OWED.

After this unit one driver verb runs that suite and writes the row. An owner who types a refusal of
slow suites also stops every grant a hook would write, in that session and on that branch, until the
owner types the opt-in again.

## 2. Scope (IN)

- **S1** — The verb. `tools/unattended/unattended.sh` gains `--pay-leg <slug> --leg "<leg name>"`, run
  by a new function `run_leg_payment`. At VERIFYING or LANDING, on a clean tracked tree, it runs the one
  held leg a red-fix record of the run's range names as not yet green, bounded by the leg's ceiling and
  recorded in the process ledger. Observed by AC1 and AC2.
- **S2** — The row. A new function `write_ledger_row` puts the leg's row in the worktree's
  `gate-ledger.tsv`, in the runner's field order, and keeps every other row. A suite that refuses to
  start writes none. Observed by AC1, AC3 and AC4.
- **S3** — One reading. The resolver and the call inside
  `tools/unattended/unattended.sh#check_red_fixes_seen` move into `read_red_fixes_seen`, which that
  function and the verb both use. The verdicts TOOL-dSettledFork-4 gives stay as they are. Observed by
  AC2 and AC5.
- **S4** — The message. `tools/unattended/unattended.sh#print_red_fixes_seen` prints the paying command
  for each held leg that reads OWED or RED. Observed by AC5.
- **S5** — The grant. `tools/unattended/gate-guard.js` reads the verb's command, resolves the suite its
  `--leg` names, and grants it on the conditions `writeTouchedSuiteGrants` holds today. Observed by AC6.
- **S6** — The refusal. The prompt branch of `tools/hooks/scratch-guard.js` reads a typed refusal, voids
  the session's grant lines, and records the refusal for the session and its branch. A later
  `slow suites:` line lifts it. Observed by AC7 and AC8.
- **S7** — The refusal binds. `tools/unattended/gate-guard.js` writes no grant while a refusal stands for
  the session or the branch, and says so in one stderr line. Observed by AC7 and AC8.
- **S8** — The docs and the rendered copies section 4 lists. Observed by AC9.
- **S9** — The arms section 7 declares. Observed by AC1, AC6 and AC7 through direct probes; the slow
  suites that hold the arms are named OWED.

## 3. Non-goals (OUT)

- What the close does with a leg that stays OWED. TOOL-dSettledFork-4 lands it and names it.
- The `check_suite_grant` block, `tools/run-gates/run-gates.sh`, `tools/push-main.sh`,
  `.githooks/pre-push`, `tools/roles/` and `tools/playbook/`.
- The flagged bar and `GATE_SELFTESTS`. The verb sets neither.
- A leg no red-fix record names. The verb is no general suite runner.
- Stopping a suite that is already running when the refusal is typed.
- Voiding another session's own typed grant. The refusal empties one session's file.

### Edges

- **consumes-from** `TOOL-dSettledFork-4` — the verdict a held OWED leg gets at the close, and the held
  line whose "its own granted suite run" this verb is. Without it an unpaid leg would still stop the run.

## 4. Design

### Where the code was read

Every citation was read at BASE `21816741`.

| Fact | Where |
|---|---|
| A record's state comes from the leg's ledger row: `ok` or `retried` is SEEN, `fail` or `timeout` is RED, at a head at or after the fix and on HEAD's history | `tools/memory-tree/build_records.py#check_red_fix_seen` |
| The ledger has one row per leg, tab-separated, merged by carrying every other leg's row and renaming | `tools/run-gates/run-gates.sh`, the block headed "THE LEDGER" |
| The manifest reader, its rows by name, and the tool-root token | `tools/memory-tree/routed_commits.py#resolve_leg_manifest`, `tools/memory-tree/tree_lib.py#parse_leg_rows`, `tools/memory-tree/coverage_join.py#resolve_prefix_token` |
| A bounded child is recorded in the process ledger of the running verb's slug | `tools/unattended/unattended.sh#run_bounded`, `tools/unattended/unattended.sh#write_proc_record` |
| A grant needs the driver's authority file, a touched kit, the block in the file, and a file name no other kit carries | `tools/unattended/gate-guard.js#writeTouchedSuiteGrants`, `tools/unattended/gate-guard.js#readGrantAuthority` |
| The owner's phrase line appends a grant and never voids one | `tools/hooks/scratch-guard.js#writeSuiteGrant` |
| An agent's write to any path holding a `suite-grants/` segment is refused | `tools/hooks/scratch-guard.js#checkGrantWrite` |
| Every slow held leg carries the opt-in block | `tools/check-slow-suites.py` |

### The verb (S1)

`run_leg_payment <slug> <leg>` does this in order. Each refusal writes nothing.

1. `check_slug`, `check_run_state`, `refuse_if_terminal`, then `check_verb_flag` for `--leg`.
2. The phase from `read_derived_phase` is VERIFYING or LANDING, else refused.
3. `GIT diff --name-only` and `GIT diff --cached --name-only` are both empty, else refused naming the
   paths. Untracked files are admitted. The run-state file counts, so the move into VERIFYING is
   committed before a leg is paid, as the verbs guide already orders.
4. `read_red_fixes_seen` lists the range's red-fix records. The leg is compared whole with each line's
   leg field:

   | The leg's lines | Answer |
   |---|---|
   | none | refused: no red-fix record of the run's range names it |
   | any reads `bar` | refused: the plain bar runs it |
   | all read `SEEN` | prints that nothing is owed, runs nothing, exits 0 |
   | any reads `OWED` or `RED` | the leg is paid |

   A reading that could not be made refuses, naming why.
5. A new `read_paid_leg <leg>` gives the manifest path, the leg's ceiling and its argv, through the
   readers in the table above: 0 with `PL_MANIFEST`, `PL_CEILING` and `PL_ARGV`, or 1 with `PL_WHY` naming
   what did not read. The name `read_leg_argv` is taken, by the reader of a leg's argv in another run's
   manifest for the inherited-red asks, which keeps its own contract. The tool root is the parent of the run-gates kit, as the runner's is. A leading
   `python` or `python3` becomes the interpreter `resolve_python` found, as the runner does.
6. HEAD is read. `GATE_LEGS` is unset for the child, and `run_bounded` runs the argv at the repository
   root with `RB_BOUND` set to the ceiling, or to `GATE_BOUND` where the leg has none.
7. The result is read as below.

| The child | Row | Verb |
|---|---|---|
| exits 0 | `ok` | one verdict line, exit 0 |
| was ended by its bound | `timeout` | the whole output and the verdict line, exit 1 |
| exits with the suite block's refusal code, 77 (PINNED, the `check_suite_grant` block) | none | the suite's own text, then that the leg stays OWED and the close lands it named; exits with that code |
| any other non-zero exit | `fail` | the whole output and the verdict line, exit 1 |
| never started, `RB_HANDLE` empty | none | `print_env_failure`, exit 2 |
| ran, and HEAD moved or a tracked file changed meanwhile | none | refused: the run measured a tree HEAD does not hold |

The refusals share one site. The driver's count of `fail` call sites sits at its shrink-only ceiling,
so a new site is not available. The site `fail 37` inside `tools/unattended/unattended.sh#run_recommend`
moves into a new function `print_call_refused <verb> <why>`, whose text is
`<verb> refuses this call and writes no record: <why>`. `run_recommend` and `run_leg_payment` both call
it. The printed text of `--recommend` does not change, so its arms hold, and the count does not move.

The carriers of a new verb are the usage header, `VERBS_SLUG`, the `VERB_REQUIRES` row
`--pay-leg --leg`, the dispatch, and a `PARITY_ROWS` row in the suite. `--leg` is already parsed, into
`RP_LEG`. Its value reaches no file unless it equals a name of the manifest.

### The row (S2)

`write_ledger_row <name> <seconds> <status> <manifest blob> <head>` writes these fields, in the
runner's order:

| Field | Value |
|---|---|
| name | the leg |
| seconds | `RB_TOOK` with `.000` after it |
| status | `ok`, `fail` or `timeout` |
| input key | `-`, the runner's spelling of no key |
| ended at | the epoch in nanoseconds |
| run id | `pay-<utc>-<pid>`, one token |
| full | empty |
| manifest blob | `git hash-object` of the manifest |
| head | HEAD as it stood when the run started |

With no key and an empty `full` field, no bar reads the row as a reusable green. The writer copies every
line whose name is not this leg to a file named by `derive_temp_path` beside the ledger, appends the row,
and renames. A field holding a tab or a line end is refused. A missing ledger is created.

`tools/run-gates/run-gates.sh` is not edited, so two writers spell one row. The parity arm derives the
runner's field count from that file's own text and compares it with a written row.

### The message (S4)

After the list, `print_red_fixes_seen` prints, once per distinct held leg reading OWED or RED:

```text
unattended: red-fix seen — <leg> is payable here: bash <driver> --pay-leg <slug> --leg "<leg>"
```

It reads the output `read_red_fixes_seen` left, not the verdict, so it holds for a list that blocks and
for one TOOL-dSettledFork-4 lets land. A leg name holding a quote, a dollar sign, a backtick or a
backslash prints no command.

### The grant (S5)

`scanDenyHits` also collects a candidate whose words hold `--pay-leg`. In the grant branch of
`checkCommand`, a new `resolvePaidLeg(words, cwd, root)` does this:

- It takes the word whose base name is `unattended.sh` and that `--pay-leg` follows, resolved against the
  command's directory. The file must exist inside the repository.
- It takes the value of `--leg`, and reads `gate-legs.json` in the parent of that driver's kit through
  `readSuiteLegs`. That function gains a floor argument, `DIRECT_CHECK_BOUND` by default and zero here,
  and each leg it returns also says whether its script word carried the tool-root token.
- It returns the suite's absolute path, under that parent where the token stood, else under the root.

The path joins the words already handed to `writeTouchedSuiteGrants`, whose conditions do not change. At
any other phase the branch is not reached, so no grant is written, and the verb itself refuses the phase.
Where a condition fails, no grant is written, the suite refuses to start, and the leg stays OWED.

### The refusal (S6, S7)

A line is a refusal when it does not begin with `>` after blanks and it holds, in any case, one of:

- `no`, `without`, `no more` or `no further`, an optional `any`, then `slow suite` or `slow suites`;
- `do not`, `don't`, `don’t` or `never`, then `run` or `start`, an optional `any`, `the` or `more`, then
  `slow suite` or `slow suites`;
- `slow suites:` with `none` or `no` as its whole list.

Matching too much only withholds a grant, so `no slow suites were run` counts too.

`extractSuiteGrant` reads the lines in order and returns the names and whether a refusal stands at the
end. A refusal line empties the names collected so far, and a phrase line after it lifts it, so the last
line decides.

The record is one append-only file, `refusals.log`, in the `suite-grants` directory of the git common
dir:

```text
<epoch seconds> TAB <refuse|lift> TAB <session id> TAB <branch ref, or ->
```

- **A refusal** appends one `refuse` row per distinct branch among the project directory's worktree and
  the payload directory's, both in that common dir, then empties `<session id>.tsv` where it exists. The
  row goes first, so a failure between the two leaves the refusal standing. A detached HEAD is written
  `-`, which matches no branch. A session id of the wrong shape is written `-` too.
- **A grant** appends its line as now. Only where `refusals.log` exists, it also appends `lift` rows for
  the same session and branches. An install that never saw a refusal gains no file.
- A refusal that could not be recorded prints one line on stdout saying so. Nothing else is printed.

The new functions are `writeSuiteRefusal` and `readHeadRef`, which reads the `HEAD` file of the
worktree's git directory.

In `gate-guard.js`, `readSuiteRefusal(common, session, ref)` reads the log. The last row whose session or
whose branch matches decides. A missing log is no refusal. A log that exists and does not read is one.
`checkCommand` asks it after a record's authority holds and before `writeTouchedSuiteGrants`. While a
refusal stands it writes no grant and prints:

```text
gate-guard: no grant — the owner refused slow suites for <this session|this branch>; the owner's own slow suites: line lifts it
```

Both files spell the log's name in a constant, `SUITE_REFUSAL_LOG`, and the gate-guard suite pins the
two equal, as it pins `SUITE_GRANT_DIR`.

### What it does not check

- Who holds the run's lease. The verb writes no record of the run.
- A bar that writes the ledger at the same moment. The later rename wins, and a lost row reads OWED.
- A held leg with no opt-in block. It is a fast one by the slow-suite checker, and it runs with no grant
  and under a refusal too.
- A manifest the conf places elsewhere than beside the kits. The hook then finds no leg, grants nothing,
  and the leg stays OWED.
- A branch name reused by a later build. The refusal stands on it until a phrase line is typed there.
- A refusal in other words, or in another language.

### The probes

Scripts live in the run's scratchpad. Fixture repositories sit at a short path under `%TEMP%`.

- **The pay probe.** A repository whose `.memory-tree.conf` sets `MEMORY_ROOT`, `FAMILIES` and
  `LEG_MANIFEST="kits/gate-legs.json"`, with a `.unattended.conf`. The manifest holds one leg whose `chunk` is
  `selftests` and whose argv is `bash {prefix}/ka/ka-suite.sh`, spelled with the repository's own `kits/`
  path in place of the token for the driver probe, and one leg of another chunk. A commit carries
  `Red-fix: held-leg`; its record is written by `build_records.py new red-fix`. The driver's
  `--phase <slug> VERIFYING` writes the grant authority. `kits/ka/` holds a `kit.toml`.
- **The hook probe.** The same repository with a stub file at `kits/unattended/unattended.sh` and the
  comment `# check_suite_grant` in the suite. JSON payloads go to each hook on stdin, with
  `CLAUDE_PROJECT_DIR` unset.

Prototyped on the base while this spec was written. The record read OWED, and a hand-planted row of the
shape above read SEEN. `--pay-leg` was refused as an unknown argument. The hook granted the suite's
direct command and wrote nothing for the verb's. `no slow suites` left the session's grant line in place.

### Inventory

| Identifier | Kind | Graded by |
|---|---|---|
| `run_leg_payment`, `read_paid_leg`, `write_ledger_row`, `read_red_fixes_seen`, `print_call_refused` | shell functions in `tools/unattended/unattended.sh` | `lexicon naming predicates` |
| `resolvePaidLeg`, `readSuiteRefusal` | functions in `tools/unattended/gate-guard.js` | `lexicon naming predicates` |
| `writeSuiteRefusal`, `readHeadRef` | functions in `tools/hooks/scratch-guard.js` | `lexicon naming predicates` |
| `SUITE_REFUSAL_LOG` | a constant in both hooks | the gate-guard suite's pin |

### Migration

None. A missing log is no refusal, and every ledger and grant file keeps its shape.

### Rollout

No switch. The verb runs only when called, and the refusal only ever withholds. A hook edit binds a
running session at once, from its own project directory.

### Files touched (estimate)

- `tools/unattended/unattended.sh`
- `tools/unattended/unattended.test.sh`
- `tools/unattended/gate-guard.js`
- `tools/unattended/gate-guard.test.sh`
- `tools/hooks/scratch-guard.js`
- `tools/hooks/scratch-guard.test.sh`
- `tools/unattended/VERBS.template.md`
- `tools/unattended/SKILL.template.md`, its verb list
- `tools/unattended/README.md`
- `tools/hooks/README.md`
- `help/slow-suites.md`: the refusal's words, what it voids, how to lift it, the paying verb and its
  `usage:` marker, and the sentence saying a later phrase never revokes a grant
- `help/red-fix-lane.md`: how a held OWED leg is paid
- `memory/guides/UNATTENDED-VERBS.md` and `.claude/skills/unattended/SKILL.md`, rendered by
  `bash tools/unattended/adopt-unattended.sh`
- `memory/map/generated/symbols.json`, regenerated by the codebase-map kit's generator, its `--write`, and
  carried by the pass commit, since the pre-commit leg `codebase-map coverage + freshness` refuses a commit
  with it stale
- `memory/LIVE.md` and `memory/builds/dSettledFork/README.md`, the rows the pre-commit index regeneration
  stages when the spec's status moves, carried by the same commit
- `memory/project/shell-role.txt`, the rows of the shell files above, through the widen door, by the
  main loop
- `memory/builds/dSettledFork/build/`, this unit's widen records and acceptance ledger

No kit version file is listed; F6 says why.

### Alternatives rejected

- A grant for any held leg the build touched, with no red-fix record. The close owes none of those.
- A refusal that only empties the session's file. The next `--pay-leg` would write the grant again.

## 5. Production-readiness checklist

- security — the write paths are the ledger in the worktree's git directory and a log agents may not
  write. The grant's conditions do not widen. A refusal outranks a grant, and an unreadable log refuses.
- perf / scale — one log read per granted command, and none for a command that names no suite. The verb
  costs the suite's own time, under its ceiling.
- error / empty / loading states — the verb's result table and the refusal's failure line above.
- observability — the verdict line, the ledger row's `pay-` run id, the process ledger, the hook's
  stderr line and the refusal log.
- risks — two writers of one row shape, held by the parity arm. An over-broad refusal phrase costs a leg
  named OWED, never a blocked landing.
- testing — the probes above and the arms of section 7; the slow suites are named OWED.
- migration — none.
- user docs — `help/slow-suites.md` and `help/red-fix-lane.md`.

## 6. Acceptance criteria

- **AC1** — When the pay probe runs `bash tools/unattended/unattended.sh --pay-leg <slug> --leg "held-leg"`
  at VERIFYING with a suite that exits 0, the verb exits 0 and
  `build_records.py seen red-fix --build <slug> --base <rev>` turns from `OWED` to `SEEN`. With a suite
  that exits 1 the verb exits 1 and the record reads `RED`.
  Red when: the driver is the one at `21816741`, which answers `unknown argument` and leaves the record
  `OWED`. Both readings are the same script, run before the pass's first edit and after its last.
- **AC2** — When the pay probe calls `--pay-leg` at BUILDING, for `bar-leg`, for a leg no record names,
  and with a tracked file changed, each call exits 1 printing
  `--pay-leg refuses this call and writes no record`, and `gate-ledger.tsv` and the suite's own marker
  file are unchanged. For a leg that already reads SEEN it exits 0 and the suite does not run.
  Red when: any of the calls starts the suite.
- **AC3** — When the pay probe's suite exits with the block's refusal code, and again when it commits
  during its run, `gate-ledger.tsv` is byte-identical before and after, and the first call prints that
  the leg stays OWED.
  Red when: a suite that never started is recorded as `fail`, or a row names a head the run did not
  measure.
- **AC4** — When a row written over a ledger holding other legs' rows is read back, the other rows are
  unchanged, `read_ledger_row` of `tools/memory-tree/build_records.py` returns the row's status and head,
  `readOpenReds` of `tools/hooks/scratch-guard.js` lists the leg after a failing run and not after a green one, and
  `awk -F'\t' '{print NF}'` gives the written row the field count of the row the bar
  runner's own `printf` writes, read from that file's text and never by running it.
  Red when: the writer leaves out the empty `full` field.
- **AC5** — When the pay probe runs `--phase <slug> VERIFYING` with the leg OWED, the output holds
  `held-leg is payable here` and the command, once for two records naming the leg. With the leg SEEN it
  holds neither. `bash -n tools/unattended/unattended.sh` exits 0.
  Red when: the base driver is used, which prints no paying command.
- **AC6** — When the hook probe feeds `gate-guard.js` the verb's command with `node`, at VERIFYING it
  writes `<session id>.tsv` naming `ka-suite.sh`, and at BUILDING it writes nothing and denies nothing.
  With a tracked file of the same name in another kit it writes nothing at VERIFYING.
  Red when: the hook is the one at `21816741`, which writes nothing at VERIFYING for the verb's command.
  Both readings are the same payload, before and after the pass's edits.
- **AC7** — When the hook probe feeds `scratch-guard.js` a prompt `slow suites: all` and then one holding
  `no slow suites`, the session's `.tsv` holds no line, `refusals.log` holds a `refuse` row naming the
  session and the branch, and `gate-guard.js` at VERIFYING then writes no grant, for this session and for
  a new session id on the same branch, printing `gate-guard: no grant`. A prompt holding
  `slow suites: ka-suite.sh` restores both.
  Red when: the hooks are the ones at `21816741`, which keep the `all` line and write the grant.
- **AC8** — When the hook probe feeds `scratch-guard.js` each wording of section 4's list, every one is
  recorded. `> no slow suites` is not. A prompt holding a refusal and then a phrase line grants, and the
  same lines in the other order refuse. A plain phrase with no log present creates no `refusals.log`. A
  Bash payload writing to that log under the `suite-grants` directory is refused with exit 2. A directory in the log's
  place makes `gate-guard.js` write no grant.
  Red when: the prompt is judged by whether it holds a phrase line anywhere.
- **AC9** — When `bash tools/unattended/adopt-unattended.sh` has rendered the copies,
  `grep -ln -e '--pay-leg' tools/unattended/VERBS.template.md tools/unattended/README.md memory/guides/UNATTENDED-VERBS.md .claude/skills/unattended/SKILL.md help/slow-suites.md help/red-fix-lane.md`
  lists every file named, `grep -l 'refusals.log' tools/hooks/README.md help/slow-suites.md` lists both,
  and `grep -n 'never revokes' help/slow-suites.md` shows nothing.
  Red when: a rendered copy was edited in its template's place and the render undid it.

## 7. Gates

The close runs the plain bar once, after the last unit is terminal. No pass runs it, and no pass runs a
self-test suite.

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `unattended kit gate` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `portability (shell lines only shrink)` · `shell hygiene (a fork spent on builtin work)` · `leak shapes (every leftover ends within its bound)` · `python resolver (behaviour + inline parity + idiom ban)` · `docs` · `help page commands` · `codebase-map coverage + freshness` · `govkit acceptance matrix` · `govkit refusal join` · `recall floor` · `recall floor arms` · `scratch-guard self-test` · `tier2-review self-test` · `adopt program selftest` · `adopt instructions selftest` · `govkit selftest` · `policy fixtures` · `check-wiring self-test` · `hook destinations self-test` · `verifier fan-out self-test` · `review-join self-test`

The self-test legs on that line are held from the plain bar, and the close names them OWED.

New arm: tools/unattended/unattended.test.sh · covers AC1 AC2 AC3 AC4 AC5 · the pay probe's cases over the suite's fixture, the parity of the written row with the runner's field count, and the `PARITY_ROWS` row; red on the driver at 21816741, which has no such verb · FLOOR_ASSERTIONS and the floor of the shard holding the block, each raised by the arm's assertions
New arm: tools/unattended/gate-guard.test.sh · covers AC6 AC7 AC8 · the verb's command at VERIFYING and at BUILDING, the shared file name, a standing refusal by session and by branch, the lift, an unreadable log, and the `SUITE_REFUSAL_LOG` pin; red on the hook at 21816741 · FLOOR_ASSERTIONS, raised by the arm's assertions
New arm: tools/hooks/scratch-guard.test.sh · covers AC7 AC8 · each wording, the quoted line, the last-line rule, the emptied session file, and no log after a plain grant; red on the hook at 21816741, whose grant line survives a refusal · FLOOR_ASSERTIONS, raised by the arm's assertions

`tools/unattended/unattended.test.sh` and `tools/hooks/scratch-guard.test.sh` are slow suites the owner
has not opted into. They are named OWED, and the main loop observes each arm RED and then GREEN through
the probes of section 4.

## 8. Open questions

- **F1 — Who runs the leg?** Options: (a) the driver, bounded by its own runner, with a second writer of
  the ledger row held by a parity arm; (b) the bar runner over a manifest of one row. (b) has one writer,
  but the runner holds such a leg back unless the self-test switch is set, and it also leaves a verdict
  file for the tree, which later readers take for a bar's.
  RESOLVED (agent, 2026-12-20, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F2 — How is "no key" spelled in the row?** Options: (a) `-`, as the runner's own writer spells it;
  (b) blank, as the brief says. The code wins: a blank field is a shape no reader has met.
  RESOLVED (agent, 2026-12-20, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F3 — Does a run ended by its bound read `fail`?** Options: (a) no, `timeout`, as the runner writes;
  (b) yes, as the brief's two statuses would have it. Both read RED in the record, and (a) says why.
  RESOLVED (agent, 2026-12-20, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F4 — Where does a refusal live?** Options: (a) one append-only log, each row naming session and
  branch; (b) one file per session and one per branch. (b) puts branch names, slashes and all, into file
  names, and a lift must find and delete files. (a) also keeps what the owner typed and when.
  RESOLVED (agent, 2026-12-20, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F5 — Which manifest does the hook read for the verb?** Options: (a) the one beside the kits of the
  driver the command names; (b) the one beside the hook. The hook runs from the session's project
  directory, which may be another worktree on another commit.
  RESOLVED (agent, 2026-12-20, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F6 — Does this unit move a kit's version line?** Options: (a) no, the lander mints it into the
  prepared merge; (b) yes, at this pass, as the brief's rules list. The header of
  `tools/memory-tree/check-verdict-epoch.sh` says the bump is not made on a branch, and
  TOOL-dSettledFork-4 settles the same question the same way.
  RESOLVED (agent, 2026-12-20, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F7 — May the verb pay a leg that reads RED?** Options: (a) yes; (b) only one that reads OWED. After a
  further fix the older red row is still the leg's row, and under (b) nothing but the flagged bar could
  replace it.
  RESOLVED (agent, 2026-12-20, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F8 — Where do the verb's refusals sit, with the driver's count of `fail` sites at its ceiling?**
  Options: (a) the one site of `--recommend`, moved into a function both verbs call; (b) a new site and a
  raised ceiling. (b) loosens a check that grades this run, and (a) needs nothing raised.
  RESOLVED (agent, 2026-12-20, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-20 · initial draft, from the spec brief
  2026-12-20-prompt-TOOL-dSettledFork-5-spec-brief, read at `21816741`.
- rev-2 · 2026-12-21 · §4 The verb (S1), Inventory, Files touched (estimate) · folds
  `2026-12-20-build-TOOL-dSettledFork-5-deviation-9` and `2026-12-20-build-TOOL-dSettledFork-5-deviation-10`: the
  manifest reader is `read_paid_leg`, since `read_leg_argv` names another function, and the pass commit carries
  the regenerated symbol index and the two index rows its hooks require. No status, criterion label or
  criterion number moves.

## 10. Reuse audit

No existing seam fits a writer of one leg's ledger row outside the bar runner, or a reader of an owner's
refusal: the runner merges a whole run's rows, and the prompt hook only ever adds. The seams extended are
`tools/unattended/unattended.sh#run_bounded` for the run, `tools/unattended/unattended.sh#check_red_fixes_seen`
for the reading, `tools/unattended/unattended.sh#derive_temp_path` for the rename,
`tools/unattended/gate-guard.js#readSuiteLegs` and `tools/unattended/gate-guard.js#writeTouchedSuiteGrants`
for the grant, and `tools/hooks/scratch-guard.js#extractSuiteGrant` with
`tools/hooks/scratch-guard.js#writeSuiteGrant` for the phrase. The manifest is read by the memory-tree
kit's own readers, named in section 4. No scout graded a listing for this unit.

The recall query found TOOL-dEarlyVerdict-12, the ask; TOOL-aWarnedSuite-1, which made the phrase the one
opt-in; TOOL-dEarlyRed-4, which let a run at VERIFYING grant one touched suite, and TOOL-dEarlyRed-12,
which bound that to the driver's authority file; and TOOL-dLinkedLibrary-114, which made the close read
the list. Each agreed with the code at `21816741`.

Recall terms used: `python tools/memory-recall/query.py "how is a held leg's red fix paid by a granted suite run and who may grant a slow suite" --terms "held leg red-fix seen OWED gate-ledger suite-grants slow suites opt-in gate-guard VERIFYING grant authority flagged bar refusal"`
