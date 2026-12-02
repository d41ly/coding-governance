# TOOL-aTetheredBrood-5 — gov's launchers own what they launch: the lander, the pre-push hook and the post-merge bar each declare themselves an owner

**Status:** CLOSED · rev-2 · 2026-11-25 · node a · Tier-2 · base 3d6c1702 · streams tooling · order 3

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-11-25-build-TOOL-aTetheredBrood-1-1-research.md](../build/2026-11-25-build-TOOL-aTetheredBrood-1-1-research.md) | research | TOOL-aTetheredBrood-1 TOOL-aTetheredBrood-2 TOOL-aTetheredBrood-3 TOOL-aTetheredBrood-4 TOOL-aTetheredBrood-6 TOOL-aTetheredBrood-7 |
| [2026-11-25-build-TOOL-aTetheredBrood-5-1-acceptance-ledger.md](../build/2026-11-25-build-TOOL-aTetheredBrood-5-1-acceptance-ledger.md) | journal | — |
| [2026-11-25-build-TOOL-aTetheredBrood-5-hookkill.py](../build/2026-11-25-build-TOOL-aTetheredBrood-5-hookkill.py) | journal | — |
| [2026-11-25-build-TOOL-aTetheredBrood-5-widen-3.md](../build/2026-11-25-build-TOOL-aTetheredBrood-5-widen-3.md) | widen | — |
| [2026-12-01-build-TOOL-aTetheredBrood-5-widen-17.md](../build/2026-12-01-build-TOOL-aTetheredBrood-5-widen-17.md) | widen | — |
| [2026-11-25-prompt-TOOL-aTetheredBrood-1-brief.md](../prompts/2026-11-25-prompt-TOOL-aTetheredBrood-1-brief.md) | research | TOOL-aTetheredBrood-1 TOOL-aTetheredBrood-2 TOOL-aTetheredBrood-3 TOOL-aTetheredBrood-4 TOOL-aTetheredBrood-6 TOOL-aTetheredBrood-7 |
| [2026-11-25-prompt-TOOL-aTetheredBrood-2-spec-brief.md](../prompts/2026-11-25-prompt-TOOL-aTetheredBrood-2-spec-brief.md) | research | TOOL-aTetheredBrood-1 TOOL-aTetheredBrood-2 TOOL-aTetheredBrood-3 TOOL-aTetheredBrood-4 TOOL-aTetheredBrood-6 TOOL-aTetheredBrood-7 |
| [2026-11-25-prompt-TOOL-aTetheredBrood-4-revision-brief.md](../prompts/2026-11-25-prompt-TOOL-aTetheredBrood-4-revision-brief.md) | research | TOOL-aTetheredBrood-4 TOOL-aTetheredBrood-6 |
| [2026-11-25-prompt-TOOL-aTetheredBrood-5-1-builder.md](../prompts/2026-11-25-prompt-TOOL-aTetheredBrood-5-1-builder.md) | journal | — |
| [2026-11-26-review-TOOL-aTetheredBrood-1-closing-diff-round1.md](../reviews/2026-11-26-review-TOOL-aTetheredBrood-1-closing-diff-round1.md) | diff-review | TOOL-aTetheredBrood-1 TOOL-aTetheredBrood-2 TOOL-aTetheredBrood-3 TOOL-aTetheredBrood-4 TOOL-aTetheredBrood-6 TOOL-aTetheredBrood-7 TOOL-aTetheredBrood-8 |
| [2026-11-26-review-TOOL-aTetheredBrood-1-closing-diff-round2.md](../reviews/2026-11-26-review-TOOL-aTetheredBrood-1-closing-diff-round2.md) | diff-review | TOOL-aTetheredBrood-1 TOOL-aTetheredBrood-2 TOOL-aTetheredBrood-3 TOOL-aTetheredBrood-4 TOOL-aTetheredBrood-6 TOOL-aTetheredBrood-7 TOOL-aTetheredBrood-8 TOOL-aTetheredBrood-9 TOOL-aTetheredBrood-10 |

<!-- /gen:spec-records -->

## 1. Goal

A stopped lander, a killed pre-push hook or a killed post-merge bar leaves processes whose session may
still be alive, or may have no session at all. Each of the three scripts registers itself as a
launcher and passes its name down in the environment, so unit 2 can attribute what it left and unit 3
can end it. The post-merge bar declares itself detached, so it outlives the session that landed.

## 2. Scope (IN)

- **S1** — One shell block, `launcher_owner_sh`, canonical in `launcher-owner.sh`, new under
  `tools/lib/`, holding one function, `write_launcher_owner`. It calls `tether.py register` and, on an answer of the
  declared shape, exports `PROCMON_OWNERS`. Every other outcome prints one line and leaves the
  environment as it was. It always returns 0. Its body is in §4. Observed by AC1 and AC5.
- **S2** — `tools/push-main.sh` carries the block inline and calls it once, for the modes that push or
  prepare, after its functions are defined and before its mode dispatch. `--carry` and `--prepared`
  register nothing, because they write nothing. The value of `PROCMON_OWNERS` before the call is kept
  in `outer_owners`. Observed by AC1 and AC6.
- **S3** — `.githooks/pre-push` carries the block inline and calls it once, directly above the line
  `$gate </dev/null &`. No other path of the hook registers: not a claim push, not a branch bar, not
  `--decide`, not an adopted verdict. Observed by AC2.
- **S4** — `tools/run-gates/post-merge.sh` carries the block inline, takes a new option
  `--owner <python> <tether.py>`, and when it is given calls the block with `--detached` after the
  `GOV_PYTHON` and `GATE_SELFTESTS` reads and before the scratch worktree is made. Without the option it
  registers nothing and behaves as today. Observed by AC4.
- **S5** — `tools/push-main.sh#run_post_merge` passes `--owner` when the kit resolved, and starts the
  post-merge bar with `PROCMON_OWNERS` set back to `outer_owners`, so a bar that outlives the lander
  never carries the ended lander as its owner. Observed by AC4.
- **S6** — A launcher call fails open. A missing kit, a missing `.process-monitor.conf`, a python that
  does not resolve, a refusal, a bad answer and a hang each leave the push and the bar exactly as they
  were. A repository without `.process-monitor.conf` prints nothing. Observed by AC5 and AC6.
- **S7** — The block is one row of the parity table in `tools/lib/resolve-python.test.sh`, as
  `gov_ref_sh` is, with one comment line naming its carriers. Observed by AC8.
- **S8** — No push lands without its hook's verdict because a cleanup ended the hook. The order that
  gives this is unit 3's. This unit owns the live fixture that observes it. Observed by AC3.
- **S9** — The shell-role ledger. Each of `tools/push-main.sh`, `.githooks/pre-push`,
  `tools/run-gates/post-merge.sh` and the suites the new arms land in, whose measured code lines rise,
  is widened through the ledger's widen door under one widen record of this unit. The new
  `launcher-owner.sh` gets its row the same way. Observed by AC9.
- **S10** — The instrument of §4 "The measurement that fixes the end order" is committed as
  `2026-11-25-build-TOOL-aTetheredBrood-5-hookkill.py` in the build's `build/` folder with a
  `**Serves:** journal` line for this unit. Observed by AC3, which runs it.

## 3. Non-goals (OUT)

- Any edit to `tools/run-gates/run-gates.sh`, `tools/unattended/unattended.sh`,
  `tools/loop/position.py` or `tools/memory-tree/routed_commits.py`. A bar run inside a session's call
  is owned by that call, and one run by the hook by the hook's launcher.
- `owner.py`, `tether.py`, the registry layout, the watcher and the decision whether a watcher is
  started. Units 2 and 3 own them. This unit calls one verb.
- The branch bar of `.githooks/pre-push`. It is an adopter's command run in the foreground of a push,
  and the call or the lander that pushed already owns it.
- Registering a post-merge bar started by hand or by remote CI. The first is owned by the session that
  started it, and the second ends with its job.
- `tools/unattended/resume-tick.sh`, whose detached start is the session itself.
- Deregistering on exit. A record whose owner is gone and which owns nothing is pruned by unit 3.
- A kit version bump by hand. The lander mints it.

### Edges

- **consumes-from** `TOOL-aTetheredBrood-2` — the reader of the owner chain by the name F1 settles, the rule that the innermost live detached launcher keeps a process, and that a live registered launcher is judged by its own record and never by what it inherited; without the last a post-merge bar is a leftover of the session that landed
- **consumes-from** `TOOL-aTetheredBrood-3` — the `register` verb for a launcher, which writes the record, starts a watcher where no session owns the launcher or it is detached, and prints the chain; and the end order that no process git started is ended while that git is alive, without which S8 fails
- **hands-off** `TOOL-aTetheredBrood-1` — the stopped-lander, stopped-bar and detached post-merge shapes as permanent catalogue rows
- **hands-off** `TOOL-aTetheredBrood-7` — the run-gates README's sentence on which launchers declare themselves, and the evidence that closes the stopped-bar row

## 4. Design

### Where the code was read

At `c48afa90e`, whose product files equal the base. Blobs: `tools/push-main.sh` `3a5bf825e879`,
`.githooks/pre-push` `a7039aa62361`, `tools/run-gates/post-merge.sh` `db37a40cb85c`,
`tools/run-gates/run-gates.sh` `4325d3c05332`. Figures from the research record are PINNED there.

- The lander's one kit resolution is `tools/push-main.sh#resolve_lander_kit`, which answers the python
  and the kit directory and needs the file under the toplevel it is landing. The post-merge start is
  in `tools/push-main.sh#run_post_merge`, at `tools/push-main.sh@3a5bf825e879:522`.
- The hook resolves its python into `_rg_py` and the runner's directory with `resolve_kit_dir` at
  `.githooks/pre-push@a7039aa62361:988`, only for a push that reads them. The bar is started at
  `.githooks/pre-push@a7039aa62361:2837` and waited on.
- `tools/run-gates/post-merge.sh` carries no python resolver and no kit resolver. It unsets `GOV_PYTHON`
  and every name ending `_PY` in its scrub, and the bar runs in a subshell of `#run_bar`.
- The process-monitor kit sits in the core layer `layer.runtime` (`tools/playbook/layers.toml`), so a
  probe for it is no edge to an optional kit and no descriptor gains an `optional` row.

### The block

```bash
write_launcher_owner() { # kind, python, tether.py, [--detached] -> 0 always; PROCMON_OWNERS exported when registered
  local out pid=$$ w="" el="[a-z][a-z-]*:[0-9]+:[0-9]+"
  local -a b=()
  { read -r w </proc/$$/winpid; } 2>/dev/null && [ -n "$w" ] && pid=$w
  type -P timeout >/dev/null && b=(timeout 30)
  out=$(${b[@]+"${b[@]}"} "$2" "$3" register --root "$PWD" --launcher "$1" --pid "$pid" "${@:4}" </dev/null 2>/dev/null) || out=""
  out=${out%$'\r'}
  if [[ $out =~ ^$el(\;$el)*$ && $out == *"$1:$pid:"* ]]; then export PROCMON_OWNERS=$out
  else echo "process-monitor: this $1 is not registered as an owner, so what it leaves behind is not cleaned up for it" >&2
  fi
  return 0
}
```

`register` reads the inherited chain from its own environment, appends one element
`<kind>:<pid>:<start>` and prints the whole chain on one line. The kinds are `push-main`, `pre-push`
and `post-merge`. The pid is the Windows pid on Git Bash, since the registry is keyed on it, and `$$`
elsewhere. `$PWD` is inside the repository at every call site, and naming it keeps an inherited
`PROCMON_ROOT` from choosing another registry. The 30 s bound is a PINNED choice: the research record's costs are milliseconds, and a hang
must not hold a landing. The watcher `register` starts holds none of the caller's streams, so the
command substitution returns at once.

### The call sites

| Script | Guard | The python and the file |
|---|---|---|
| `tools/push-main.sh` | the mode is neither `carry` nor `prepared`, and `$top/.process-monitor.conf` exists | `resolve_lander_kit process-monitor tether.py`, as `run_post_merge` resolves its own kit |
| `.githooks/pre-push` | `_rg_py` is set and `$top/.process-monitor.conf` exists | `resolve_kit_dir "$_rg_py" process-monitor tether.py "$top/${GOV_KITROOT:-.}"`, and the file exists under `$top` |
| `tools/run-gates/post-merge.sh` | `--owner` was given | its two arguments, each an existing file |

The conf test comes first, so a repository that never adopted the kit pays no python start. A resolve
miss is silent, because the kit is not there to register with.

`--owner` hands post-merge two paths the lander has already resolved, in place of about 165 lines of (PINNED)
inlined resolvers in a script that runs no python today. It is an argument and not a variable, since
the script's scrub exists so that the environment chooses no program. The usage line and the header
gain the option.

The program the hook starts is read from the pushing tree, as every leg of the bar is. The hook reads
one line of its answer, against the grammar above, and reads nothing else of it. A child cannot change
the hook's variables, so no verdict depends on it.

### What each ending leaves, and who ends it

| Ending | What carries what | Ended by |
|---|---|---|
| the lander is stopped in a live session | git, the hook and the bar carry `push-main`; the bar also `pre-push` | the session's watcher, as leftovers of the launcher |
| the hook is killed | the bar carries `pre-push`, which is gone | the same |
| the lander's session is killed | the same, and the session is gone too | the session's watcher within its bound, or the next session start |
| a lander with no session is stopped | the same | the launcher's own watcher |
| the lander ends after a landing | the post-merge bar carries only `outer_owners` and its own record | nobody: `LIVE` while it runs |
| the post-merge bar is killed | its legs carry `post-merge`, detached and gone | its own watcher |

A process the lander starts that detaches itself, as `git maintenance` can, carries `push-main` and is
ended once the lander has ended. Whether one was started is UNVERIFIED here. An interrupted repack
leaves git's temporary files and loses no object.

Observed on node a on 2026-11-25, in one probe: a Git Bash shell that exports a name after it started
shows it in `/proc/<pid>/environ`, and so does its subshell. On Linux that file is the environment at
exec. So the launcher's own row is judged by its record there, and the first edge says it.

Between the post-merge bar's start and its registration it carries only the session's identity. While
the session lives it is kept, because `nohup` ignores SIGHUP. Where the session ends inside that
window, the grace of two reads covers it. UNVERIFIED under a host so loaded that the reads before S4's
call take longer than the grace.

### The name of the chain

The brief's I5 spells it `GOV_OWNERS`. The runner's reuse digest hashes every exported name that
matches `GATE_*|GOV_*|*_PY|GIT_*|PYTHON*|LC_*|LANG|TZ`
(`tools/run-gates/run-gates.sh@4325d3c05332:3828`) except six, and the runner is not edited. The chain
holds a pid and a start time, so under that name no two pushes ever share a key. A FULL bar after a red
re-runs only the failed legs through that digest, under the lineage mode the hook asks for
(`.githooks/pre-push@a7039aa62361:2671`), and that saving would be gone on every fix push. A name under
`PROCMON_` matches no pattern. F1 settles it.

### The measurement that fixes the end order

`signal-killed-hook-reads-as-success` (`memory/gotchas/`) says a hook ended by TerminateProcess is read
by git as a success. Unit 3 ends by TerminateProcess, descendants first, so a cleanup of a stopped
lander would end the hook while the `git push` waiting on it lives, and land the push with no bar.

The probe, run by this writer on node a on 2026-11-25 and PINNED: a fixture repository whose hook traps
TERM, HUP and INT, writes its own Windows pid and waits on a `sleep`, pushed to a bare repository beside
it by a python program that ends only those processes, through their handles.

| What was ended | Exit code handed to TerminateProcess | git's exit | The remote's `main` |
|---|---|---|---|
| the hook first | 1, 9, 15, 143, 256 and 2304, one run each | 0 in all six | the pushed commit, in all six |
| `git push` first, then the hook | 9 | 1 | nothing |

No exit code helps, and only the order does. So the rule this unit consumes is an order over ancestry:
a process is not ended while a live process of the git program is its ancestor; the git goes first, and
where that git is not itself to be ended, neither is what it started. It binds every git hook, a commit
hook among them, and not only this one. On POSIX git reads a signal death as a failure, so the order
is harmless there. AC3 observes it through the real verbs.

### Inventory

| Identifier | Kind | Cell |
|---|---|---|
| `write_launcher_owner` | shell function | `lexicon naming predicates`, `sh.function` (graded: satisfies) |
| `launcher_owner_sh` in `launcher-owner.sh` | parity block and its file | `python resolver (behaviour + inline parity + idiom ban)` |
| `PROCMON_OWNERS` | environment name | none; the reader is unit 2's |
| `--owner` | option of `post-merge.sh` | `run-gates evidence`, the post-merge arms |

### Files touched (estimate)

- `launcher-owner.sh` (new, in the folder `resolve-python.test.sh` is in)
- `tools/lib/resolve-python.test.sh`
- `tools/push-main.sh`
- `tools/push-main.test.sh`
- `.githooks/pre-push`
- `.githooks/pre-push.test.sh`
- `tools/run-gates/post-merge.sh`
- `tools/run-gates/run-gates.evidence.test.sh`
- `memory/project/shell-role.txt`
- `memory/map/generated/symbols.json`, regenerated

The unit regenerates the map's `symbols.json` by `gen_map.py --write` in its own commit, because the
`codebase-map coverage + freshness` leg refuses a stale one at the commit. Two concurrent passes each
do, and the merge tool, `tools/unattended/pass-tree.sh`, re-renders it.
`memory/project/shell-role.txt` is this unit's alone in the group: unit 6 adds no shell line.

### Alternatives rejected

- **The lander registers the post-merge bar for it, from outside.** The chain its children must carry
  holds its Windows pid, which is not known until after `nohup` has replaced the process it started.
- **A wrapper that registers itself and runs the script.** It puts one more process and one more point
  of failure in front of every landing.
- **The hook declares itself detached, so a cleanup never ends it.** It closes the ungated landing, and
  it leaves a stopped lander's bar running to its wall, which is hours.
- **Keeping `GOV_OWNERS` and dropping it from the hook's reuse view.** The view serves the push mode
  alone; the lineage mode reads the shell's own environment.

## 5. Production-readiness checklist

- security — the answer is one line matched against a closed grammar before it is exported; the option is an argument and not a variable; the chain holds a kind, a pid and a time, and no secret; the ungated landing of §4 is closed by an order with a live fixture
- perf / scale — at most three python starts per landing, before a bar of minutes; a claim push, a branch push and an unadopted repository pay none
- error / empty / loading states — every failure is one line and no change of behaviour; a hang is bounded at 30 s (PINNED)
- observability — the launcher record names the kind, pid and start; a failed registration is said on stderr
- risks — a wrong chain name is silent, which AC1 and AC7 observe from both sides; the git order rests on unit 3, which AC3 observes
- testing — direct fixtures per criterion; the suites' new arms run at the close
- migration — additive: an adopter without the kit, or with an older one whose `register` refuses, sees one line or none
- user docs — the run-gates README sentence is unit 7's; the script headers are written here

## 6. Acceptance criteria

Every fixture sits under a short folder of `%TEMP%`, its environment carries neither `CLAUDE_PID` nor
`CLAUDE_CODE_SESSION_ID` of the live session, and only processes it started are ended, by handle.

- **AC1** — When `push-main.sh` lands in a fixture repository holding the kit and a conf, from a hooks
  directory whose `pre-push` prints `PROCMON_OWNERS` to a file, the file reads `push-main:<pid>:<start>`,
  `<common-dir>/procmon/launchers/` held one record of that kind, pid and start, and `--carry` and
  `--prepared` there write no record.
  Red when: the call is missing, is made for a read-only mode, or the pid is the Git Bash one.
- **AC2** — When the shipped `.githooks/pre-push` pushes the fixture's default branch with a stub bar
  that prints its environment, the stub reads a chain ending in `pre-push:<pid>:<start>`, after
  `push-main:` where the lander pushed. A push of another branch and a `--decide` run write no record.
  Red when: the call sits below the bar's start, or above an exit that starts no bar.
- **AC3** — When `hookkill.py` runs its sweep case on node a, with a fixture lander ended through its
  handle while its hook waits, `tether.py sweep` in that fixture under `reap` leaves no member of the
  fixture's job alive within the declared bound, and `git rev-parse -q --verify main` in the fixture's
  remote prints nothing.
  Red when: the hook is ended before the `git push` that waits on it, which the instrument's hook-first
  case shows landing the commit.
  cost: about one grace per run.
  fixture: a job object; not exercised on POSIX, where the case prints that.
- **AC4** — When a fixture landing declares `GATE_POST_MERGE=local` with a stub bar that waits, the
  post-merge record is detached, the bar's environment ends in `post-merge:<pid>:<start>` and holds no
  `push-main:` element, `tether.py sweep --dry-run` names none of its processes after the lander has
  exited, and once the post-merge shell is ended by handle a sweep ends the bar's. The same script
  started with no `--owner` writes no record.
  Red when: `run_post_merge` hands the lander's own chain down, or `--detached` is not passed.
- **AC5** — When `tether.py` in the fixture is replaced in turn by one that exits 3, one that prints
  `x:y`, one that prints a valid chain without this launcher, and one that sleeps 60 s, each landing (PINNED)
  succeeds, prints the not-registered line once per launcher that called it, and hands the bar the
  environment it had before.
  Red when: a failed registration refuses the push, exports its answer, or holds past the 30 s bound (PINNED).
- **AC6** — When the fixture has no `.process-monitor.conf`, `push-main.sh` at the base and at this unit
  print the same bytes over one landing, shas and times aside, and start no python for the kit.
  Red when: an unadopted repository prints the line or resolves the kit.
- **AC7** — When the pattern on the runner's `digest-env-names` line is extracted with `sed` and
  `PROCMON_OWNERS` is matched against it in a bash `case`, it does not match, and `GOV_OWNERS` does.
  Red when: the chain is exported under a name the reuse digest hashes.
- **AC8** — When `awk` cuts the `launcher_owner_sh` block out of `launcher-owner.sh` and out of
  the three carriers, the four are byte-identical, and `grep -c "^launcher_owner_sh|" tools/lib/resolve-python.test.sh`
  prints 1.
  Red when: one carrier drifts by a byte, or the table has no row.
- **AC9** — When `git diff --name-only` runs over the pass, it names none of the four files of §3, and
  each shell file it names whose measured code lines rose has its widened row in
  `memory/project/shell-role.txt`.
  Red when: the runner is edited, or a row is typed past the ledger's door.
  permission: the widen door is run by the main loop.

## 7. Gates

The close runs these:

`push-main self-test` · `pre-push self-test` · `pre-push run-log line` · `run-gates evidence` · `run-gates gov canary` · `python resolver (behaviour + inline parity + idiom ban)` · `portability (shell lines only shrink)` · `lexicon naming predicates` · `layer dependencies (the core never depends on an expansion)` · `install-prefix (shipped surface)` · `process-monitor wiring` · `measure-legs selftest` · `recall floor` · `recall floor arms`

New arm: tools/push-main.test.sh · covers AC1 AC5 AC6 · a stub `tether.py` that prints the chain, then one that exits 3 · none
New arm: .githooks/pre-push.test.sh · covers AC2 · the call moved above the adopted-verdict exit, which then registers with no bar · none
New arm: tools/run-gates/run-gates.evidence.test.sh · covers AC4 · `--owner` dropped from the start, which leaves the record absent · none
New arm: tools/lib/resolve-python.test.sh · covers AC8 · one byte changed in a carrier's copy · none

## 8. Open questions

- **F1 — what is the owner chain's environment name?** Options: (a) `GOV_OWNERS`, as the brief's I5
  spells it; (b) `PROCMON_OWNERS`. (a) enters the runner's reuse key on every
  push, so the lineage reuse after a red never hits again, and the runner may not be edited, which is
  §3. (b) costs the sibling specs one word each and nothing else. Recommendation (b).
  RESOLVED (agent, 2026-11-25, delegated): (b), and the siblings that spell the other name are corrected
  before the first code pass, by the cross-read of the interface axis.
  options: (b) > (a) · pick: (b) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F2 — how does the post-merge bar find the kit?** Options: (a) two arguments from the lander; (b) the
  two resolver blocks inlined. (b) also registers a bar started by hand, at about 165 more shell lines
  against a ledger that only shrinks. Recommendation (a).
  RESOLVED (agent, 2026-11-25, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-11-25 · initial draft.
- rev-2 · 2026-11-25 · folded `2026-11-25-prompt-TOOL-aTetheredBrood-4-revision-brief`: in §4
  the map's `symbols.json` is regenerated in the unit's own commit and joins Files touched.
  Nothing else moved.

## 10. Reuse audit

`python tools/codebase-map/reuse_lookup.py "a launcher publishes an owner token its children inherit"`
ranked no such publisher: its candidates are the prefix-token resolver and the scratch-owner walk,
`resolve_owned_work`, which owns folders and not processes. The seams extended, read in source:
`tools/push-main.sh#resolve_lander_kit` and `#run_post_merge`; the resolver pair and `_rg_py` of
`.githooks/pre-push`; the inline-block convention with its parity table in
`tools/lib/resolve-python.test.sh`, as `gov_ref_sh` uses it; and unit 3's `register` verb. Recall
returned `TOOL-aFrugalTurnstile-8`, which designed the detached start, `TOOL-aSignalledHook-1` and the
gotcha class, which the measurement of §4 extends to every exit code and to the order, and
`TOOL-aBriskPreflight-6`, the reason no claim push pays a python start here.

Recall terms used: `lander push-main pre-push post-merge nohup detached signal owner orphan reap launcher procmon`
