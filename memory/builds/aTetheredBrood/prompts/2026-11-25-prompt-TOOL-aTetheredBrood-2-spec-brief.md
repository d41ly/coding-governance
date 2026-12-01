# Spec brief — aTetheredBrood: the shared design every unit's spec is written against

**Serves:** research TOOL-aTetheredBrood-1 TOOL-aTetheredBrood-2 TOOL-aTetheredBrood-3 TOOL-aTetheredBrood-4 TOOL-aTetheredBrood-5 TOOL-aTetheredBrood-6 TOOL-aTetheredBrood-7
**Caused-by:** TOOL-aTetheredBrood-1

Read first: the build README, the prompt record `2026-11-25-prompt-TOOL-aTetheredBrood-1-brief.md`
(its constraints C1 to C9 bind every unit, its T1 to T8 are the acceptance), and the research record
`2026-11-25-build-TOOL-aTetheredBrood-1-1-research.md`, whose design section settles the mechanism and
names the rejected candidates with the test that rejected each. Every measured figure is PINNED to the
research record; cite it.

## The order

| Order | Units | Why |
|---|---|---|
| 1 | TOOL-aTetheredBrood-2, TOOL-aTetheredBrood-4 | disjoint write sets: the process-monitor kit's new reader; the hooks kit's refusal and the wait helper |
| 2 | TOOL-aTetheredBrood-3 | judges and ends through unit 2 |
| 3 | TOOL-aTetheredBrood-5, TOOL-aTetheredBrood-6 | launchers declare owners unit 2 reads; the hook starts and reports unit 3 |
| 4 | TOOL-aTetheredBrood-1 | the catalogue runs every shape through units 2 to 6 |
| 5 | TOOL-aTetheredBrood-7 | adoption, docs, soak, re-judged rows, over what landed |

Each spec's header tail carries `order <n>`. Each declares its `### Edges` against the others.

## Shared interface I1 — the identity reader (unit 2, `owner.py` in the process-monitor kit)

Pure readers, no kill. Standard library and ctypes only.

- `read_process_table()` → rows keyed on winpid with `winpid`, `win_ppid`, `image`, `start` (creation
  time, exact integer), `msys_pid` or None. Windows: one ToolHelp snapshot plus process times, no
  PowerShell, so a watcher may run it every tick. POSIX: `/proc`. It REFUSES, raising, when it reads
  nothing or cannot see its own pid; it never returns an empty table.
- `read_identities(rows)` → winpid → identity. Two sources, joined on winpid: Windows environment and
  current directory through the process parameters, for native rows; and ONE Git Bash shell reading
  `/proc/*/environ`, `cwd`, `sid`, `status`, `fd/1`, `fd/2`, `winpid` with builtins only, for Git Bash
  rows. Linux: `/proc` in Python. Keys: `session`, `owner_pid`, `sid`, `sid_alive`, `cwd`,
  `sighup_ignored`, `task_file`, `launchers`, `source`. Only the named owner keys are ever kept: an
  environment block holds secrets, so no other variable is stored, printed, logged or returned.
  A source that fails is REPORTED in a `blind` list naming it; it never reads as "no identity".
- `derive_ownership(rows, identities, registry, repo)` → winpid → `(verdict, owner, reason)`, PURE
  over its inputs so every safety case is a table fixture. Verdicts, closed: `LIVE`, `LEFTOVER`,
  `KEPT`, `UNSURE`, `FOREIGN`.

Rules, first match wins, stated in the research record's design section and made exact here by the spec:

1. No gov evidence at all → `FOREIGN`. Evidence is a registered session's `session` and `owner_pid`
   pair, or a declared launcher of this repository. A `CLAUDE_PID` of an unregistered session is
   FOREIGN: another repository's sessions run on this machine.
2. The harness process itself, any process that is some live identity's `owner_pid`, and this
   process's own chain → `KEPT`.
3. A live ancestry to the registered owner process → `LIVE`. Parent edges reuse `scope.py#build_edges`'
   age rule: a parent younger than its child is no parent.
4. Innermost live declared DETACHED launcher → `LIVE`.
5. Standing in another git repository (nearest `.git` whose common dir is not this one) → `KEPT`.
   Graphical program (PE subsystem 2) or a visible window, or a name in the conf's keep list → `KEPT`.
6. Registered owner gone (pid not present, or present with another creation time) → `LEFTOVER` of the
   session. A declared launcher gone → `LEFTOVER` of that launcher.
7. Owner alive, process cut off: `KEPT` when SIGHUP is ignored, when a live Windows parent's image is
   `nohup.exe`, when it or a descendant listens on a socket; `LIVE` when `sid_alive`; `UNSURE` while an
   older live direct child of the owner process that carries the session's identity could own it, a
   child whose `task_file` is known and differs being refuted; else `LEFTOVER` of the call.
8. A Git Bash stub with no identity whose live native child is judged takes that child's verdict.
   Everything else with partial evidence → `UNSURE`, with the missing evidence named.

A descendant of a LEFTOVER by a live edge joins it only when its own verdict is LEFTOVER or it carries
no evidence at all; a KEPT, LIVE, UNSURE or otherwise FOREIGN-with-evidence descendant is never joined.

## Shared interface I2 — the registry (unit 3 writes, unit 2 reads)

`<git-common-dir>/procmon/`: `sessions/<session id>.json` (`session`, `owner_pid`, `owner_start`,
`owner_image`, `root`, `registered`); `launchers/<kind>-<pid>-<start>.json` (`kind`, `pid`, `start`,
`detached`, `registered`); `watch/<session id>.json` (heartbeat: `pid`, `start`, `at`, counts of the
last sweep, `blind`); `sweeps.log`, capped, one line per ended process. Written atomically by rename. A
record whose owner is gone and which owns nothing is pruned.

## Shared interface I3 — the cleanup (unit 3, `tether.py` in the process-monitor kit)

- `register`, `sweep [--dry-run] [--session <id>]`, `watch`, `status` verbs.
- `sweep` ends every `LEFTOVER` that has been LEFTOVER at two reads a grace apart, descendants first,
  one process at a time: open ONE handle, re-read through it the creation time and the identity, and
  end through that same handle, so a reused pid cannot be hit. POSIX uses a pidfd where the kernel has
  one and re-reads start time immediately before the signal otherwise, saying so.
- Verification is a second read, as `reap.py#check_settled_survivors` does; a survivor is reported,
  never claimed. Each end appends a `tree-killed` health line, as `reap.py` does.
- `watch` runs while its owner lives, then until the bound after the owner's end, then exits. At most
  one per owner, by the heartbeat's pid and start. Every live watcher, and every session start, also
  sweeps sessions and launchers of THIS repository whose owner is gone, so a killed watcher is covered.
  A watcher never ends anything of a live session other than its own.
- Conf keys, declared once in the kit's template conf and read by one reader:
  `PROCMON_OWNER_MODE` (`reap`, `report`, `off`), `PROCMON_OWNER_BOUND_S` (120),
  `PROCMON_OWNER_TICK_S` (20), `PROCMON_OWNER_GRACE_S` (40), `PROCMON_KEEP`. Grace plus two ticks stays
  under the bound, checked. The template ships `report`; this repository's own conf declares `reap`.
  An unreadable or out-of-set value is a refusal that reads as blind, never as a default.

## Shared interface I4 — the refusal and the wait (unit 4)

- `leak-rows.js` in the hooks kit: `checkLeak(cmd)` → null or `{ row, text, instead }`, reusing
  `scanCommandHeads` and the quoted-text view of `scratch-guard.js`. Rows: R1 a process substitution
  whose command never ends (`tail` following, `sleep`, `yes`, an endless `while`/`until`); R2 a
  following `tail` with neither `--pid` nor an enclosing `timeout`. Heredoc bodies, quoted text and
  comments are not commands. `--scan <files>` runs the same predicate over shell files.
- `scratch-guard.js` calls it once in `main`, for every caller, main loop included, after the scratch
  verdict; a throw admits (C4). A handful of lines only: another branch rewrites that file.
- The replacement is `wait.py` in the process-monitor kit: one process, no children for file and text
  conditions, a required bound, exit 0 when met and a distinct exit when the bound passes.
- Not refused, because they are ordinary and owned by units 2 and 3: `&`, `nohup`, `setsid`, `timeout`,
  a bounded `tail`, a `Monitor` pipeline. The spec says so and T7 measures the refusal over the
  scripts and transcripts, counts only.

## Shared interface I5 — launchers (unit 5)

`push-main.sh`, `.githooks/pre-push` and `tools/run-gates/post-merge.sh` each register one launcher and
export `GOV_OWNERS` (the chain appended to, `;`-joined, each `<kind>:<pid>:<start>`) and start a
watcher for themselves where no session owns them. `post-merge.sh` registers `detached`. The gate
runner itself is NOT edited: a bar run inside a call is owned by that call, and one run by the hook by
the hook's launcher. `unattended.sh` is NOT edited either; its ledger keeps its job.

## Shared interface I6 — what a session reads (unit 6)

`procmon-hook.js`: at SessionStart it registers the session and starts its watcher, detached, with
nothing inherited open; on the throttled path it starts no process; off the throttle it checks the
heartbeat and prints one line when the watcher is missing, stale or blind, and the counts
`found = ended + kept + unsure` with each unsure named. Silence means a fresh heartbeat that read
everything. It never blocks a call and always exits 0. `scope.py`'s `unattributable` count is corrected
to the population its documents describe.

## Units 1 and 7

Unit 1: `leak_shapes.py` in the process-monitor kit, the ONE catalogue: per shape its fixture command,
how its owner ends, the expected verdict and the bound; a live runner under a job-object oracle that is
independent of owner.py; the safety cases of T3, each with a staged break that turns it red; the scan of
gov's own scripts by the refusal's predicate; `T4`. A gate leg with a declared ceiling, safe beside
other sessions, ending only its own fixtures. A shape absent from the catalogue that a gov script uses
reds it.

Unit 7: `help/` page or section, kit READMEs, adopter steps and fragments, the soak instrument of T6,
the T5 and T7 measurements, and the re-judged open rows of `aReapedSpinner` and `aReapedTicket` about
process cleanup, each closed by this build or left open with the reason written on the row's
disposition. Gov's own conf declares `reap`.

## Constraints every spec repeats

No full bar or self-test suite in a pass. Nothing under `tools/loop/position.py`,
`tools/memory-tree/routed_commits.py`, `tools/run-gates/run-gates.sh`, `tools/unattended/unattended.sh`.
Kit version markers move with the bytes they mark. Fixtures end only processes they started, found by
their own handle or job. The launching shell of a fixture never carries the live session's own
`CLAUDE_PID` or `CLAUDE_CODE_SESSION_ID`.
