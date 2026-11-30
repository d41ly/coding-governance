# TOOL-aTetheredBrood-2 — the identity reader: every process names its owner from what it inherited, and one pure function judges it

**Status:** CLOSED · rev-1 · 2026-11-25 · node a · Tier-2 · base 3d6c1702 · streams tooling · order 1

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-11-25-build-TOOL-aTetheredBrood-1-1-research.md](../build/2026-11-25-build-TOOL-aTetheredBrood-1-1-research.md) | research | TOOL-aTetheredBrood-1 TOOL-aTetheredBrood-3 TOOL-aTetheredBrood-4 TOOL-aTetheredBrood-5 TOOL-aTetheredBrood-6 TOOL-aTetheredBrood-7 |
| [2026-11-25-build-TOOL-aTetheredBrood-2-1-acceptance-ledger.md](../build/2026-11-25-build-TOOL-aTetheredBrood-2-1-acceptance-ledger.md) | journal | — |
| [2026-11-25-prompt-TOOL-aTetheredBrood-1-brief.md](../prompts/2026-11-25-prompt-TOOL-aTetheredBrood-1-brief.md) | research | TOOL-aTetheredBrood-1 TOOL-aTetheredBrood-3 TOOL-aTetheredBrood-4 TOOL-aTetheredBrood-5 TOOL-aTetheredBrood-6 TOOL-aTetheredBrood-7 |
| [2026-11-25-prompt-TOOL-aTetheredBrood-2-1-builder.md](../prompts/2026-11-25-prompt-TOOL-aTetheredBrood-2-1-builder.md) | journal | — |
| [2026-11-25-prompt-TOOL-aTetheredBrood-2-spec-brief.md](../prompts/2026-11-25-prompt-TOOL-aTetheredBrood-2-spec-brief.md) | research | TOOL-aTetheredBrood-1 TOOL-aTetheredBrood-3 TOOL-aTetheredBrood-4 TOOL-aTetheredBrood-5 TOOL-aTetheredBrood-6 TOOL-aTetheredBrood-7 |
| [2026-11-26-review-TOOL-aTetheredBrood-1-closing-diff-round1.md](../reviews/2026-11-26-review-TOOL-aTetheredBrood-1-closing-diff-round1.md) | diff-review | TOOL-aTetheredBrood-1 TOOL-aTetheredBrood-3 TOOL-aTetheredBrood-4 TOOL-aTetheredBrood-5 TOOL-aTetheredBrood-6 TOOL-aTetheredBrood-7 TOOL-aTetheredBrood-8 |
| [2026-11-26-review-TOOL-aTetheredBrood-1-closing-diff-round2.md](../reviews/2026-11-26-review-TOOL-aTetheredBrood-1-closing-diff-round2.md) | diff-review | TOOL-aTetheredBrood-1 TOOL-aTetheredBrood-3 TOOL-aTetheredBrood-4 TOOL-aTetheredBrood-5 TOOL-aTetheredBrood-6 TOOL-aTetheredBrood-7 TOOL-aTetheredBrood-8 TOOL-aTetheredBrood-9 TOOL-aTetheredBrood-10 |

<!-- /gen:spec-records -->

## 1. Goal

`owner.py` in the process-monitor kit reads, for every process on the machine, which session, call or
gov launcher it was started for, after its parent has died and whatever its command line says. It then
gives each process one verdict from a closed set. It ends nothing. The kit's present fence cannot see
a process whose command line names no root and whose ancestry is dead, which is the whole population
this build exists for.

## 2. Scope (IN)

- **S1** — `read_process_table()`: one row per process, keyed on `winpid`, with `win_ppid`, `image`,
  `start` and `msys_pid`. Windows takes one ToolHelp snapshot plus each process's creation time and
  starts no process. Linux reads `/proc`. It raises `OwnerRefused` when it reads nothing, when it
  cannot see its own pid, and on a host with neither source. It never returns an empty table.
  Observed by AC1 and AC2.
- **S2** — `read_identities(rows)` returns `(identities, blind)`. `identities` maps a winpid to the
  keys of §4. On Windows it joins two sources on the winpid: the process parameters of each process,
  and one Git Bash shell over `/proc`. On Linux it reads `/proc`. A source that fails, answers partly
  or cannot be started is one line in `blind` naming it. Observed by AC3, AC4 and AC5.
- **S3** — Only the three owner names are ever kept out of an environment block, and a task file path
  only when it matches the harness's own shape. No other value is stored, printed, logged or returned.
  Observed by AC6.
- **S4** — `read_registry(common_dir)` reads the records of interface I2 and returns sessions,
  launchers and a `blind` list. A record that does not parse or lacks a field is named there and never
  skipped. An absent registry directory is named there too. Observed by AC7.
- **S5** — `derive_ownership(rows, identities, registry, repo, blind=())` returns a winpid to
  `(verdict, owner, reason)`. It reads nothing but its arguments, so every safety case is a table
  fixture. The verdicts are `LIVE`, `LEFTOVER`, `KEPT`, `UNSURE` and `FOREIGN`, closed. The rules are
  §4's, first match wins. Observed by AC8, AC9, AC10 and AC11.
- **S6** — A blind source never reads as clean and never kills: with any entry in `blind`, no verdict
  is `LEFTOVER`. Observed by AC12.
- **S7** — `owner.py --print` prints one tab-separated line per process that is not `FOREIGN`, then one
  summary line whose figures are derived and add up. Exit 0 answered, 1 refused, 3 answered with a
  blind source. `--all` prints the `FOREIGN` rows too. Observed by AC13.
- **S8** — The arms land in `tools/process-monitor/selftest.py`, and `owner.py` joins the guard of the
  leg `process-monitor census selftest` in its one declaration, the registry row, with the manifest
  re-rendered from it. Observed by AC14.

## 3. Non-goals (OUT)

- Ending, signalling or suspending a process. Unit 3 does, through this module's verdicts.
- Writing the registry, pruning it, the conf keys and their reader. Unit 3 owns them, and passes the
  keep list in `repo`.
- Any change to `census.py`, `scope.py`, `classify.py` or `reap.py`. Their readers keep their bytes.
  The `unattributable` figure of `scope.py` is unit 6's.
- Declaring an owner. Unit 5's launchers export the chain this unit reads.
- A harness the Claude Code environment does not mark. Only `CLAUDE_PID` and `CLAUDE_CODE_SESSION_ID`
  are read.
- A POSIX host without `/proc`, macOS among them. The reader refuses there by name.

### Edges

- **hands-off** `TOOL-aTetheredBrood-1` — the three readers whose verdict each catalogue row states
- **hands-off** `TOOL-aTetheredBrood-3` — the table, the identities with their blind list, the verdicts with owners and reasons, the registry reader, the three states of an owner, the live parent edges of `build_owner_edges`, and the fact that a second `read_identities` made while a handle is open cannot name another process
- **hands-off** `TOOL-aTetheredBrood-5` — the reader of the owner chain under `PROCMON_OWNERS`, the rule that the innermost live detached launcher keeps a process, and the rule that a live registered launcher is judged by its own record
- **hands-off** `TOOL-aTetheredBrood-6` — the verdict counts, the reasons and the `blind` list a session line is made of
- **hands-off** `TOOL-aTetheredBrood-7` — the verdicts, the rules and the limits of §4 the documents name

## 4. Design

Standard library and `ctypes` only. Every figure below that cites the research record is PINNED there
(`2026-11-25-build-TOOL-aTetheredBrood-1-1-research.md`). Every other one is PINNED to a probe this
writer ran on node a on 2026-11-25.

### The process table

Windows: `CreateToolhelp32Snapshot` with `Process32FirstW` and `Process32NextW` gives `winpid`,
`win_ppid` and `image`. `OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION)` with `GetProcessTimes` gives
`start`, the creation FILETIME as one integer. A process that refuses the open has `start` None.
Measured: 244 rows, 58 of them refused, 7.2 ms. `msys_pid` is None in this table, because only a (PINNED)
Git Bash shell knows it and this read starts no process; `read_identities` supplies it.

Linux: `/proc/<pid>/stat` fields 4 and 22, parsed after the last `)`, and `comm`. `winpid` and
`msys_pid` are both the pid. `start` is field 22, clock ticks since boot. Across a reboot an equal
pid and tick count reads as the same owner still alive, which is the direction that ends nothing.

### The identity keys

| Key | Value | Source |
|---|---|---|
| `session` | `CLAUDE_CODE_SESSION_ID` where it matches `[A-Za-z0-9_-]{8,64}` | environment |
| `owner_pid` | `CLAUDE_PID` where it is digits | environment |
| `launchers` | `PROCMON_OWNERS` as a list of `(kind, pid, start)`, outermost first | environment |
| `sid` | the session leader's Git Bash pid | `/proc/<pid>/sid` |
| `sid_alive` | whether that pid is in the same listing | derived |
| `cwd` | the current directory, a native absolute path | process parameters, or `/proc/<pid>/cwd` on Linux |
| `repo` | the git common directory of the nearest `.git` at or above `cwd`, or empty | derived from `cwd` |
| `sighup_ignored` | bit 0 of `SigIgn`, or None where no mask is read | `/proc/<pid>/status` |
| `task_file` | fd 2's target, else fd 1's, only where it ends `/<session>/tasks/<id>.output` for this row's own session | `/proc/<pid>/fd` |
| `msys_pid`, `msys_ppid` | the Git Bash ids | `/proc/<pid>/winpid`, `/proc/<pid>/ppid` |
| `gui` | PE subsystem 2 of the image file, or a visible top-level window | image path, `EnumWindows` |
| `listens` | the pid owns a listening TCP socket | `GetExtendedTcpTable`, or `/proc/net/tcp*` joined to `/proc/<pid>/fd` |
| `source` | `windows`, `git-bash`, `both`, `linux`, `denied` or `unread` | which reader answered |

`repo`, `msys_pid`, `msys_ppid`, `gui` and `listens` extend the brief's I1 list. They are inputs the
rules need, and rule 5 and rule 7 could not be pure without them. Every key is always present.

The chain's name is `PROCMON_OWNERS`, the module constant `OWNERS_ENV` and spelled nowhere else in the
kit. Unit 5's F1 settles it in place of the brief's `GOV_OWNERS`.
An element is `[a-z][a-z-]*:<digits>:<digits>`, elements joined by `;`. A value that does not match
whole is dropped, and the row's reason says the chain did not parse. A value of that shape crossed
Git Bash to a native child unchanged in three runs.

**Process parameters.** `NtQueryInformationProcess` gives the process environment block. The
parameters pointer is at 0x20. In the parameters the current directory is the UNICODE_STRING at 0x38,
the environment pointer is at 0x80 and its size at 0x3f0 (the research record's `peb.py`, and the
writer's probe for 0x38). One handle serves the read, and the creation time is re-read through that
handle: a mismatch with the row drops the identity. The block is read up to 1 MiB, and a larger one is
`unread`. A refused open is `denied`. A Git Bash process keeps its native current directory in step
with `cd` (observed), so no Git Bash path is ever converted.

**The Git Bash shell.** One `bash -c` through `resolve_bash_py`, whose block this module carries
inline and calls once per process. The body walks `/proc/[0-9]*` with builtins alone: `mapfile` on
`environ` keeping the three names, and `read` on `winpid`, `ppid`, `sid` and `status`. Each variable
is emptied before each row, because a row whose files vanish otherwise repeats the row before it
(observed). The two descriptors are read by one `/usr/bin/find` with `-printf '%p\037%l\036'`, since
no builtin reads a link; 46 links took 0.09 s. The body prints one record per row and ends with a
line holding the word `end` and the number of rows it listed. Records use the bytes 0x1f and 0x1e,
which none of the three names can carry once matched. The shell is bounded at 20 s and its standard (PINNED)
input is closed. Measured over 12 reads on a loaded node: 0.2 s to 2.8 s.

A read that does not exit 0, or has no `end` line, or whose count differs from its records, is blind.
A second table is taken after the shell ends. A row gone from it, or present with another `start`,
loses its identity. An image under the resolved Git's `usr/bin` that stands in both tables and that
the shell did not list, or listed with an empty environment, has `source` `unread`. A first version of
this read missed live rows in two probes on node a, and the cause was not found, so a missed row must
not read as a process with no owner.

### The rules

`state(pid, start)` is `ALIVE` when the table holds that pid with that start, `GONE` when it holds no
such pid or holds it with another readable start, and `UNKNOWN` when its start cannot be read.
That function is `derive_owner_state`. Ancestry is `build_owner_edges(rows, identities)`, which is
`scope.py#build_edges` over rows adapted to it: `age_s` is minus `start`, so its comparison is exact,
and infinity where `start` is None. `msys_pid` and `msys_ppid` come from the identity.

The registry holds one session record per file under `sessions/`, so one session id can have several,
a resumed session's older ones among them (unit 3's F1). The evidence of a row is a session record whose
`session` and `owner_pid` both match, or a chain element that equals a launcher record. Where several
records match, the one with the latest `owner_start` not after the row's `start` is the row's. One matching half of a pair is partial evidence. An owner pid
that no registered session names is none, because other repositories' sessions run on this machine.

`owner` is `(kind, id, pid, start)`, `kind` one of `session`, `call` and `launcher`, the last two fields
those of the record; a verdict that rests on no record has none. Every `KEPT`, `UNSURE` and `LIVE` row
with evidence carries its owner too, so a caller can tell whose it is. `reason` opens with the rule's
number from this table, or `step <n>`, so rule 2's rows can be told from every other `KEPT`.

| Rule | Condition, first match wins | Verdict |
|---|---|---|
| 1 | `conhost.exe`, or no evidence and no partial evidence | `FOREIGN`; a Git Bash stub and an `unread` row go to rule 8 |
| 2 | a registered owner process that is `ALIVE`, a process any identity names as `owner_pid`, or `repo["self"]` and its ancestry | `KEPT` |
| 3 | a live ancestry to the session's owner process, or, with no registered session, to a live registered launcher of its chain | `LIVE` |
| 4a | the row is itself a live registered launcher that is detached | `LIVE` |
| 4b | the innermost `ALIVE` element of the chain is registered and detached | `LIVE` |
| 4c | the innermost `ALIVE` element is registered and not detached, and the session is not `GONE` | `LIVE` |
| 4d | the innermost `ALIVE` element is in no record | `UNSURE` |
| 5 | `repo` is another common directory, or `gui`, or the image is in the keep list | `KEPT` |
| 6 | the session's owner is `UNKNOWN` | `UNSURE` |
| 6a | the session's owner is `GONE` | `LEFTOVER` of the session |
| 6b | the innermost registered launcher is `GONE`, with declared detachment, a session whose owner is `ALIVE`, and a launcher that is not detached | `KEPT` |
| 6c | the innermost registered launcher is `GONE` otherwise | `LEFTOVER` of the launcher |
| 7a | the session's owner is `ALIVE`, with declared detachment | `KEPT` |
| 7b | `sid_alive` | `LIVE` |
| 7c | an older live direct child of the owner carries the session's identity and is not refuted | `UNSURE`, naming that child |
| 7d | none of those | `LEFTOVER` of the call |
| 8 | a Git Bash stub with no identity whose live native child is judged | that child's verdict |
| 8a | an `unread` row, two sources that disagree, and any partial evidence | `UNSURE`, the missing evidence named |

Declared detachment is SIGHUP ignored, a live Windows parent whose image is `nohup.exe`, or a listening
socket of the row or of a descendant. A detached launcher's children inherit its ignored SIGHUP, so
the mask says nothing once that launcher has gone. A chain element that is in no record and is `GONE`
is ignored: it was pruned, or belongs elsewhere.

A child of rule 7c is refuted when both task files are known and differ. The child's task file is its
own, or that of its nearest live descendant that has one, because the harness's direct child is Git's
wrapper, which has no `/proc` entry (observed: `claude.exe`, then the wrapper, then the shell).

Four closing steps run over those verdicts, in this order.

1. **A `LEFTOVER` needs whole evidence.** With `cwd` empty, `start` None, or no source that read its
   environment, it becomes `UNSURE` naming what is missing.
2. **A live ancestor protects.** A `LEFTOVER` with a live ancestor that is `KEPT`, `LIVE` or `UNSURE`
   takes that verdict, the ancestor named. A terminal inside an editor an agent opened is the case: it
   carries the session's identity and is the owner's program. A `FOREIGN` ancestor protects nothing.
3. **The tree joins.** A descendant of a `LEFTOVER` by live edges that carries no evidence, and whose
   environment was read, is `LEFTOVER` of the same owner, unless rule 2 or rule 5 holds for it, when
   it is `KEPT`. A descendant with evidence keeps its own verdict. A `denied` one is `UNSURE`, and
   `conhost.exe` stays `FOREIGN`, because it ends with its console and its image reads as graphical.
4. **Blindness.** With `blind` not empty every `LEFTOVER` is `UNSURE`, the reason naming the source.

`denied` rows with no live ancestor holding evidence stay `FOREIGN` and are counted. They belong to
another user or to the system, and gov starts nothing there.

`repo` is `{"common_dir", "keep", "self"}`. The common directory is found by walking up from a
directory to the nearest `.git`; a `.git` file is followed through its `gitdir:` line and that
directory's `commondir` file, and no git process is started. Paths are compared by `os.path.realpath`
and `os.path.normcase`.

### Inventory

Functions, graded by the lexicon cell `py.function`, each answered `OK` by the lexicon's own
`--suggest`: `read_process_table`, `read_identities`, `read_registry`, `derive_ownership`,
`derive_owner_state`, `derive_repo_common`, `read_windows_identity`, `read_msys_identities`, `parse_msys_identities`,
`read_posix_identities`, `parse_owner_chain`, `build_owner_edges`, `read_window_pids`,
`read_listener_pids`, `check_gui_image`, `render_ownership`. One type, `OwnerRefused`, in `py.type`.
One constant,
`OWNERS_ENV`. The flags are `--print` and `--all`.

### Limits, stated in the module's docstring

- A graphical process that a call started in the background is kept and reported, `pythonw.exe` among
  them. `gui` has no Linux counterpart: there only the keep list and the repository rule stand for it.
- A process standing in a fixture repository is kept and reported, because that is another repository.
- A process of another Cygwin or MSYS2 installation has no readable identity and is `FOREIGN`.
- A native leftover carries no task file, so while an older call lives it is `UNSURE`, not `LEFTOVER`.
- The POSIX half is exercised by captured fixtures only. Node a is Windows.

### Rollout

Dark: nothing calls the module until unit 3. The map's generated files are regenerated once by the
main loop after the order-1 group and are in neither unit's write set, so the two passes stay disjoint.

### Files touched (estimate)

- `tools/process-monitor/owner.py`
- `tools/process-monitor/selftest.py`
- `tools/govkit/registry.toml`
- `tools/gate-legs.json`
- `memory/guides/SESSION-KICKOFF.md`, whose watch line names the manifest: `last-audit` re-stamped

### Alternatives rejected

- Extending `census.py`. Its Windows read starts PowerShell and one `ps`, and `run_bounded` bounds each
  at 90 s; a watcher could not run it each tick. The gate profiler reads its rows by field (PINNED).
- `scope.py` admission by the identity. The fence answers which rows are ours by path, and its answer
  feeds an age rule. A second meaning there would change what `reap.py` may kill.
- Asking Windows for the command line. The research's leftovers name no path, and text is never
  evidence of an owner.

## 5. Production-readiness checklist

- security — an environment block holds secrets. Only three names are matched, by exact name, and
  their values by shape; the rest of the block is dropped inside the reading function. The shell body
  filters before it prints. Nothing is written to disk. The read needs no right the user lacks.
- perf / scale — 7.2 ms for the table, 28 ms for every readable block (research record), and one shell
  bounded at 20 s. Nothing here runs on the throttled path (PINNED).
- error / empty / loading states — an empty table, a missing own pid and an unsupported host raise; a
  failed source is `blind`; a row that vanished between reads loses its identity.
- observability — `--print` is the whole surface. Its summary carries every count, `denied` and
  `unread` among them.
- risks — a wrong `LEFTOVER` ends somebody's process in unit 3. The order of the rules, whole evidence,
  ancestor protection and the blindness step all fall toward not ending.
- testing — every rule is a table row with a red twin; the live reads are observed on node a only.
- migration — N/A, a new module with no stored state.
- user docs — unit 7 writes them, from the rules and limits above.

## 6. Acceptance criteria

- **AC1** — When `owner.py --print --all` runs on node a, it prints a row
  for a fixture process the probe started, whose start equals the FILETIME `GetProcessTimes` answers
  for that pid in the probe's own call.
  Red when: the table is taken from another source, or the start is rounded.
- **AC2** — When `read_process_table` runs with its snapshot call replaced by one that answers no row,
  and again by one that omits the caller's pid, each raises `OwnerRefused`.
  Red when: either returns a list.
- **AC3** — When a fixture owner that exports its own `CLAUDE_PID` and a fresh session id starts, in
  Git Bash, a three-turn loop of `read -t 1 < <(tail -f /dev/null)` and the call exits,
  `read_identities` gives every surviving `tail` that session, that owner pid, a `cwd` and a dead `sid`.
  Red when: the shell reader is skipped, since the Windows block of such a row holds neither name.
  fixture: the launching shell carries neither name of the live session, and the fixture is ended by
  the handles it holds.
- **AC4** — When the same owner starts `python -c` in the background from Git Bash, `read_identities`
  gives the native row both names with `source` `windows`, and the Git Bash stub above it neither.
  Red when: the parameters reader is skipped.
- **AC5** — When `read_identities` runs with `GOV_BASH` naming an absent path, with a shell that prints
  no `end` line, with one that prints a count one too high, and with one that outlives the bound, each
  answers a `blind` line naming `git-bash`, and `--print` exits 3.
  Red when: any of the four reads as a machine with no Git Bash process.
- **AC6** — When a fixture process carries a fourth exported name holding a random value, no byte of
  that value is in the pickled return of `read_identities`, nor in what `--print --all` writes.
  Red when: the environment is kept whole, or the filter runs after the print.
- **AC7** — When `read_registry` reads a fixture directory holding one good session record, one cut
  short and one launcher record with no `detached` field, it returns one session and two `blind`
  lines, each naming its file. Over an absent directory it returns one `blind` line.
  Red when: a bad record is skipped without a line.
- **AC8** — When `derive_ownership` runs over the table fixture of §4's rules, one fixture row per rule
  row, each verdict and owner is the table's. A row of an unregistered session is `FOREIGN`, and one of
  a registered session under another owner pid is `UNSURE`. A row whose session has an archived record of
  a `GONE` owner and a record of an `ALIVE` one is `LEFTOVER` only when its `owner_pid` is the archived
  one's.
  Red when: any rule row is removed from the function, one run per row.
  figure: the number of fixture rows is DERIVED from the table in the arm.
- **AC9** — When the owner's pid is in the table given to `derive_ownership` with another start, its
  rows are `LEFTOVER` of the session; with an equal start, `LIVE` or judged by rule 7; with a start of
  None, `UNSURE`.
  Red when: the owner is matched by pid alone.
- **AC10** — When a `KEPT` editor holds a live console child that carries the ended session's identity,
  `derive_ownership` gives that child `KEPT`. When a `LEFTOVER` shell holds a child with no
  evidence, a child in the keep list and a `denied` child, they are `LEFTOVER`, `KEPT` and `UNSURE`.
  Red when: closing step 2, or the rule 5 test of step 3, is removed.
- **AC11** — When the post-merge record is detached and `ALIVE`, `derive_ownership` gives its own row
  and its children `LIVE` after the session is `GONE`. With the record `GONE` the children are
  `LEFTOVER` of the launcher, SIGHUP ignored or not. With the chain's innermost element `ALIVE` and in
  no record they are `UNSURE`.
  Red when: rule 4 is removed, or the mask protects a child of a gone detached launcher.
- **AC12** — When the fixture of AC8 is judged by `derive_ownership` with one `blind` entry, no verdict
  is `LEFTOVER` and the count of `UNSURE` rose by the number of those rows.
  Red when: closing step 4 is removed.
- **AC13** — When `owner.py --print` runs in a scratch repository with no
  registry, its five verdict counts add up to its row count, no row is `LEFTOVER`, and it exits 3
  naming the absent registry as blind.
  Red when: an absent registry exits 0.
- **AC14** — When `python tools/run-gates/leg_factory.py --write` runs a second time,
  `git diff --stat` of `tools/gate-legs.json` is what it was after the first, and
  `grep -c "process-monitor/owner.py" tools/gate-legs.json` answers one or more.
  Red when: the registry row gains the path and the manifest is not re-rendered.

## 7. Gates

The kit's own suite is held, so the main loop runs it directly at the close.

`process-monitor census selftest` · `process-monitor wiring` · `govkit selfcheck` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `lexicon naming predicates` · `codebase-map coverage + freshness` · `kit version markers` · `measure-legs selftest` · `policy fixtures` · `recall floor` · `recall floor arms` · `run-gates canary` · `run-gates gov canary`

New arm: tools/process-monitor/selftest.py · covers AC8 AC9 AC10 AC11 AC12 · one copy of the module per rule row with that row removed · none
New arm: tools/process-monitor/selftest.py · covers AC2 AC5 AC6 AC7 · a stub snapshot, four stub shells, one planted secret, three planted records · none
New arm: tools/process-monitor/selftest.py · covers AC3 AC4 · the shell reader, then the parameters reader, each stubbed to answer nothing · none

## 8. Open questions

- **F1 — how does the shell read a descriptor's target?** The brief says builtins only. Options: (a)
  one `find` beside the builtins; (b) `cd -P` into each link's directory; (c) leave the task file out.
  (b) cannot read a file link and makes the reader stand in other processes' directories, which can
  block their removal on Windows; it was observed standing in a sibling worktree. (c) drops the only
  refutation rule 7c has. (a) adds one process to the read. Recommendation (a).
  RESOLVED (agent, 2026-11-25, delegated): (a).
  options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F2 — where does the working directory of a Git Bash process come from?** Options: (a) the Windows
  process parameters; (b) `/proc/<pid>/cwd` with a path conversion. (b) needs `cygpath` or the mount
  table. (a) was observed to follow `cd`. Recommendation (a).
  RESOLVED (agent, 2026-11-25, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F3 — does a live ancestor protect a leftover?** The brief's join rule speaks of descendants of a
  `LEFTOVER` and is silent on descendants of a `KEPT` one. Options: (a) closing step 2; (b) the brief's
  rules alone. Under (b) a console inside an editor an agent opened is ended when the session ends,
  against the prompt's C2. Recommendation (a).
  RESOLVED (agent, 2026-11-25, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F4 — what does declared detachment protect from a launcher's end?** Options: (a) nothing; (b) the
  process, while its session lives and the launcher is not itself detached. The research record's fork
  keeps such a process until its session ends, which is (b). Recommendation (b).
  RESOLVED (agent, 2026-11-25, delegated): (b).
  options: (b) > (a) · pick: (b) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-11-25 · initial draft.

## 10. Reuse audit

`python tools/codebase-map/reuse_lookup.py "attribute a running process to the session that started it"`
ranked the run log's session readers, which read transcripts, and `scope.py`'s seam, which admits by
path. No existing seam fits attribution by inheritance. The seams extended, read in source:
`tools/process-monitor/scope.py#build_edges` for the two-graph parent edges and their age rule,
`tools/lib/resolve_bash.py#scan_bash` as its inline block, and the refusal stance of
`tools/process-monitor/census.py#scan_processes`. The research record's `peb.py` and the shell line of
its `proto.py` are the instruments the readers are rebuilt from. Recall returned
`TOOL-aReapedSpinner-14`, the tree this unit makes attributable, and the closing review that found
`unattributable` counts another population. The candidate designs and the test that rejected each are
in the research record.

Recall terms used: `orphan reap process-monitor census fence unattributable ancestry ledger tail sleep beacon killpg job-object taskkill`.
