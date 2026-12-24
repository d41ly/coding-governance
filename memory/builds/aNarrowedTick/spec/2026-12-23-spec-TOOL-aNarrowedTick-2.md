# TOOL-aNarrowedTick-2 — the node tick reports a run stopped by a login or usage-limit error as one owner item

**Status:** CLOSED · rev-2 · 2026-12-23 · node a · Tier-2 · base 2199c446a025 · streams tooling · order 2 · closes TOOL-aCountedHours-22 · ratified 2026-12-23

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-aNarrowedTick-1-agent-ledger.md](../build/2026-12-23-build-TOOL-aNarrowedTick-1-agent-ledger.md) | log | TOOL-aNarrowedTick-1 |
| [2026-12-23-build-TOOL-aNarrowedTick-2-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-aNarrowedTick-2-1-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-aNarrowedTick-2-deviation-1.md](../build/2026-12-23-build-TOOL-aNarrowedTick-2-deviation-1.md) | deviation | — |
| [2026-12-23-build-TOOL-aNarrowedTick-2-deviation-2.md](../build/2026-12-23-build-TOOL-aNarrowedTick-2-deviation-2.md) | deviation | — |
| [2026-12-23-build-TOOL-aNarrowedTick-2-deviation-3.md](../build/2026-12-23-build-TOOL-aNarrowedTick-2-deviation-3.md) | deviation | — |
| [2026-12-23-build-TOOL-aNarrowedTick-2-deviation-4.md](../build/2026-12-23-build-TOOL-aNarrowedTick-2-deviation-4.md) | deviation | — |
| [2026-12-23-build-TOOL-aNarrowedTick-2-deviation-5.md](../build/2026-12-23-build-TOOL-aNarrowedTick-2-deviation-5.md) | deviation | — |
| [2026-12-23-build-TOOL-aNarrowedTick-2-research-login-stop.md](../build/2026-12-23-build-TOOL-aNarrowedTick-2-research-login-stop.md) | research | — |
| [2026-12-23-build-TOOL-aNarrowedTick-2-widen-1.md](../build/2026-12-23-build-TOOL-aNarrowedTick-2-widen-1.md) | widen | — |
| [2026-12-23-build-TOOL-aNarrowedTick-2-widen-2.md](../build/2026-12-23-build-TOOL-aNarrowedTick-2-widen-2.md) | widen | — |
| [2026-12-24-build-TOOL-aNarrowedTick-2-red-fix-1.md](../build/2026-12-24-build-TOOL-aNarrowedTick-2-red-fix-1.md) | red-fix | — |
| [2026-12-23-prompt-TOOL-aNarrowedTick-1-brief.md](../prompts/2026-12-23-prompt-TOOL-aNarrowedTick-1-brief.md) | research | TOOL-aNarrowedTick-1 |
| [2026-12-23-prompt-TOOL-aNarrowedTick-2-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aNarrowedTick-2-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aNarrowedTick-2-10-builder.md](../prompts/2026-12-23-prompt-TOOL-aNarrowedTick-2-10-builder.md) | log | — |
| [2026-12-23-prompt-TOOL-aNarrowedTick-2-11-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aNarrowedTick-2-11-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aNarrowedTick-2-12-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-aNarrowedTick-2-12-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aNarrowedTick-2-2-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aNarrowedTick-2-2-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aNarrowedTick-2-3-researcher.md](../prompts/2026-12-23-prompt-TOOL-aNarrowedTick-2-3-researcher.md) | log | — |
| [2026-12-23-prompt-TOOL-aNarrowedTick-2-4-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aNarrowedTick-2-4-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aNarrowedTick-2-5-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-aNarrowedTick-2-5-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aNarrowedTick-2-6-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aNarrowedTick-2-6-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aNarrowedTick-2-7-builder.md](../prompts/2026-12-23-prompt-TOOL-aNarrowedTick-2-7-builder.md) | log | — |
| [2026-12-23-prompt-TOOL-aNarrowedTick-2-8-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aNarrowedTick-2-8-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aNarrowedTick-2-9-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aNarrowedTick-2-9-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aNarrowedTick-2-fold.md](../prompts/2026-12-23-prompt-TOOL-aNarrowedTick-2-fold.md) | research | — |
| [2026-12-23-review-TOOL-aNarrowedTick-1-closing-diff-round1.md](../reviews/2026-12-23-review-TOOL-aNarrowedTick-1-closing-diff-round1.md) | diff-review | TOOL-aNarrowedTick-1 |
| [2026-12-24-review-TOOL-aNarrowedTick-1-closing-diff-round2.md](../reviews/2026-12-24-review-TOOL-aNarrowedTick-1-closing-diff-round2.md) | diff-review | TOOL-aNarrowedTick-1 |

<!-- /gen:spec-records -->

## 1. Goal

A run whose session stops on an expired login or a usage limit tells nobody, and one such run waited 5.7 hours
(PINNED 2026-12-22, the ask's measure) until a person looked. This unit makes the node tick read the end of the run's own transcript from outside that session, and
raise one owner item, pushed to the owner, for each such stop.

## 2. Scope (IN)

- **S1** — `owner_items.py stopped <build> <transcript> [--dry-run]` finds a stop at the end of a transcript, or says
  why it could not look. Observed by AC1, AC2, AC4, AC5 and AC6.
- **S2** — A stop raises one owner item of the new kind `session-stopped` through `raise_owner_item`. One unbroken run
  of error records is one item, whatever the number of ticks. Observed by AC1, AC2 and AC3.
- **S3** — An item of this kind is pushed while an owner session reads as open, unless `notify.owner-items` is
  `turn-end-only`. Every other kind keeps the presence test. Observed by AC1 and AC9.
- **S4** — The tick calls the verb for each run it reads LIVE or STALE, before that verdict's own row acts, and for no
  other verdict. Observed by AC1, AC7 and AC8.
- **S5** — The tick's call can post when the tick was started by a scheduler, which gives it no session id. Observed by
  AC1.
- **S6** — The tick writes one health event beside each newly raised item and each failed call, and none beside a
  duplicate. Observed by AC1, AC3 and AC10.
- **S7** — A failed call prints one line on standard error and changes neither the decision nor the exit. Observed by
  AC10.
- **S8** — `--dry-run` prints what would be raised, and posts, pushes and logs nothing. Observed by AC8.
- **S9** — A start with `--build` never calls the verb. Observed by AC11.
- **S10** — The help page, the kit's README, the docstring of `owner_items.py` and the header of the tick say what is
  reported and what has to be registered first. Observed by AC12.

## 3. Non-goals (OUT)

- Starting, stopping, resuming or messaging any real build, and signing in for the owner.
- Any change to how the tick resumes, restarts or relaunches a run.
- The limit hold of the supervisor, which raises `hold-ceiling` for the headless acts it launched.
- The stall recorder and `check_login`. The research record shows that neither finds these stops.
- Registering the tick or a notification channel on any machine, and shipping a channel row. Both wait for the owner.
- A program that acts on the answer to the item. `resume` and `withdraw` tell the owner what the choices are, and the
  owner carries out the one taken.
- The other mailbox writes of the tick. `raise restarts`, `decide` and the waits run with no session id too, and the
  driver refuses a post without one. That defect is older than this unit and is reported to the driver of this build.
- A second notice when an open episode changes from a limit to an expired login. One episode is one item.

### Edges

- **consumes-from** `TOOL-aNarrowedTick-1` — the `--build` argument of `tools/runtime/resume-tick.sh` and its early exit
  above the step calls. Without it, S9 cannot hold: a start walks every worktree and would report other builds' stops.
- **consumes-from** external — a node tick registered with the scheduler and a row at `point.notification-adapters`.
  Without the first nothing runs this report, and without the second the item is posted and pushed nowhere.

## 4. Design

### Current code

| Fact | Where |
|---|---|
| One item is one mailbox question. The same kind, build and key a second time prints `already open` and exits 0 | `tools/runtime/owner_items.py#raise_owner_item` |
| The message id is made of the build, the item, the kind and the subject, among others. The body, the time and the session are no part of it | `tools/unattended/unattended.sh#derive_message_id` |
| A push needs `check_owner_present` to answer `no`, and any `owner: yes` binding whose transcript moved within ten minutes answers `yes` | `tools/runtime/owner_items.py#check_push_due` |
| The push is decided once, at the raise. A duplicate is never pushed | `tools/runtime/owner_items.py#raise_owner_item` |
| A post with no `CLAUDE_CODE_SESSION_ID` prints `mail — not written: no session id` and exits 2 | `tools/unattended/unattended.sh#write_mail_post` |
| The record door judges the word `absent` as the node writer, and admits it on that writer's own mail ref | `tools/memory-tree/gov_record.py#run_door` |
| `--liveness` prints `transcript:`, the path or `absent`. The tick reads the output and drops that line | `tools/unattended/unattended.sh#print_liveness`, `tools/runtime/resume-tick.sh#read_liveness` |
| A LIVE run returns from `run_tick` at its beat row, and a STALE one may be relaunched | `tools/runtime/resume-tick.sh#run_tick` |

### The stop

`read_session_stop(path)` reads the last 1 MiB of the file, a constant named `STOP_TAIL_BYTES`. It drops the first line
of a cut window, since that line is a fragment, and skips a line that is no JSON object. It walks the records from the
newest back and keeps those of type `assistant` that are not `isSidechain`.

| The newest such record | Answer |
|---|---|
| does not carry `isApiErrorMessage: true` | no stop, and the verb prints nothing |
| is an API error whose `error` is in `STOP_ERRORS` | a stop |
| is any other API error, `server_error` among them | no stop, and the verb prints nothing |
| is not in the window, or the file cannot be read | one line that says so, exit 0, no item |

`STOP_ERRORS` holds `authentication_failed`, `oauth_org_not_allowed`, `account_on_hold`, `billing_error` and
`rate_limit`. The research record saw the first and the last on this node. The other three are UNVERIFIED here.

User, queue and untimed records decide nothing, because the idle wake keeps writing them while the login is expired.
The age of a record decides nothing either.

For a stop, the walk goes on back through API-error records of any class until it meets a normal assistant record or the
start of the file. Where the window holds errors and no normal reply, the reader reads a window twice as long, again and
again, until it meets one of the two, so the key of a long stop does not move. A window with no assistant record is not
read further back. The oldest error record met opens the episode. Its `timestamp`, cut to whole seconds and held to
`STAMP_RE`, is the item's key. A stop with no such timestamp is a refusal, exit 2, because no key could tell two
episodes apart.

The reset is `quotaLimits.resetsAt` of the newest record, whole seconds since 1970, printed as a UTC stamp. A value that is
no integer or that no date holds is left out.

### The verb

`run_stopped` prints one of these lines first, and then, for a stop, the lines of `raise_owner_item`:

```text
session stop — <build> · <error> · since <utc>[ · resets <utc>]
session stop — <build> · not read · <why>
```

It raises the kind `session-stopped` with the options `resume` and `withdraw`, recommending `resume`, the key above and
the note `stopped: <error> · since <utc>[ · resets <utc>]`. The exit is the exit of the raise. With `--dry-run` the first
line ends ` · would raise session-stopped (dry-run)` and nothing else happens.

The class comes from the closed set and the two stamps are rendered here, so no text of the transcript reaches the
item, the push or the health log.

### The push

`check_push_due` gains a `kind` argument, which `raise_owner_item` passes. After the `turn-end-only` test it answers yes
for a kind in `PUSHED_WHILE_PRESENT`, a tuple holding `session-stopped` alone. The stopped run has just written its
own transcript, so under an `owner: yes` binding the presence test would skip the one push this item gets. The push of
a park and the reminder are untouched.

### The tick

`read_liveness` keeps the `transcript:` line in `RL_TRANSCRIPT`. One line in `run_tick`, after the ELSEWHERE row and
before the LIVE row, calls the new function:

```bash
case "$RL_VERDICT" in LIVE|STALE) run_session_stop "$slug" ;; esac
```

| Verdict of `derive_liveness` | The report |
|---|---|
| `LIVE` | called. The idle wake keeps a stopped run LIVE |
| `STALE` | called before the row that may kill and relaunch |
| `HELD` | not called. The run already waits on a recorded reason with its own restart |
| `ELSEWHERE` | not called. The run's own worktree reports it |
| `TERMINAL`, `FINISHED-UNSTAMPED` | not called. The run's work is finished, also where the tick still relaunches the second one for its stamp |
| `UNBOUND` | not called. The walk skips a record with no session before this point |

A run leased on another node, and one whose liveness probe failed, return before this line, as today.

`run_session_stop` works in this order:

1. Where `RL_TRANSCRIPT` is empty or `absent`, or no runtime kit resolves, it prints one line on standard error and
   returns 0.
2. It runs the verb in `$ROOT`, as `run_owner_items` runs `decide`, with
   `CLAUDE_CODE_SESSION_ID="${CLAUDE_CODE_SESSION_ID:-absent}"` for that one call. Standard output goes to a scratch
   file, for the reason `scan_worktrees` gives, and is then printed. With `DRY_RUN` set it passes `--dry-run`.
3. A line that opens `mail — posted`, whatever the exit: the health event `session-stopped`, its detail the text after
   `session stop — `.
4. Any other exit than 0: one line on standard error, `resume-tick: <slug> · session stop — exited <rc>; the decision
   and the tick's exit are unchanged`. Where no line opens `mail — posted`, also the health event
   `session-stop-unreported`, its detail `<slug> · exited <rc>` and none of the verb's text, since the last line of a
   failed fetch is the remote's URL and may hold a credential.
5. It returns 0 in every case. A dry run writes no health event.

The value `absent` is the word the driver already uses for a write with no session, in the request draw of
`tools/unattended/unattended.sh`. A tick started by hand from a session posts as that session.

### What it does not check

- That the owner read the item, or that a push arrived. A failed push is not tried again.
- A stop between two ticks that ended by itself. A stop that a tick saw and that then ends leaves its item open until the
  deadline, and silence then takes `resume`.
- A stop with more than `STOP_TAIL_BYTES` of other records behind its newest error. It reads `not read`.
- A stop inside a sub-agent, whose records are not in the main transcript.
- A project with `RUN_CLAIMS` off. It has no mailbox, so each tick leaves the health event and raises nothing.

### The fixture

`owner_fixture.py` gains five cases over its `World`. A case plants a transcript under a scratch `CLAUDE_CONFIG_DIR`,
where the driver looks for it, and writes run-state files that name one session each, `run-branch: refs/heads/main` and
no foreign host. The transcripts carry a marker word in the text of each error record.

The tick runs `owner_items.py` as a process, which reads the `points.toml` beside it and not the registry this process
planted. So `World.build_install` copies the seven kits the tick reaches, the `INSTALL_KITS`, into the world with the
planted registry beside them, and the tick runs from that copy.

| Case | What it runs |
|---|---|
| `stopped-tick` | one world with four builds: `fxOwn` stopped by its login, `fxLim` by a limit, `fxHeld` held and `fxDone` landed, all four over a transcript that ends in an error. The whole tick over the four, then over `fxOwn` alone, the other three removed, then with `--build fxOwn` |
| `stopped-cleared` | the verb alone, over transcripts that must raise none, each beside a twin that differs in the graded record and is a stop. The twin of AC4 raises through the verb, and those of AC5 are read by `read_session_stop` |
| `stopped-dry` | the whole tick with `--dry-run` over one STALE run |
| `stopped-turn-end` | the verb with the owner present, under two values of `notify.owner-items`, and a `fork` raise beside it under `push-when-away` alone |
| `stopped-refused` | the whole tick over a remote that cannot resolve and whose URL holds the marker word as a credential, beside a run with no transcript. Then the verb alone with `RUN_CLAIMS` off |

Two rules keep the fixture from acting on the node. The world of a stopped case is built with `lease=False` and holds no
build lease, since the tick starts a supervisor for a live one where the node's tick is registered. `World.run_tick`
reads `--claims` before every tick, and runs nothing where a lease is live or held or where that read fails. And a STALE
run is only ever ticked with `--dry-run`, since the real row launches the CLI. The tick runs with `CLAUDE_CODE_SESSION_ID`
taken out of its environment, as a scheduler starts it.

### Inventory

| Name | Where | Graded by |
|---|---|---|
| `stopped`, the verb | `tools/runtime/owner_items.py` | the parser's closed verb list |
| `session-stopped`, the kind, in `OWNER_ITEM_KINDS` | `tools/runtime/owner_items.py` | `raise_owner_item` refuses an unknown kind |
| `STOP_ERRORS`, `STOP_TAIL_BYTES`, `PUSHED_WHILE_PRESENT` | `tools/runtime/owner_items.py` | constants |
| `read_session_stop`, `run_stopped` | `tools/runtime/owner_items.py` | `lexicon naming predicates` |
| `run_session_stop`, `RL_TRANSCRIPT` | `tools/runtime/resume-tick.sh` | `lexicon naming predicates` for the function |
| `session-stopped`, `session-stop-unreported`, the health events | `tools/runtime/resume-tick.sh` | the token test of `add_health_event` |
| `run_case_stopped_tick`, `run_case_stopped_cleared`, `run_case_stopped_dry`, `run_case_stopped_turn_end`, `run_case_stopped_refused` | `tools/runtime/owner_fixture.py` | `lexicon naming predicates` |
| `World.write_transcript`, `World.write_run_facts`, `World.run_tick`, `World.build_install`, `World.read_stops`, `build_stop_record` | `tools/runtime/owner_fixture.py` | `lexicon naming predicates` |
| `INSTALL_KITS`, `TICK_TIMEOUT_S`, `MARKER`, `IDLE`, `REPLY`, and the `World` arguments `conf` and `lease` | `tools/runtime/owner_fixture.py` | constants and arguments |

### Rollout

Live at the merge with no switch, and inert on a node with no registered tick. No task runs the tick on node a today, by
the research record, so the owner hears nothing until one is registered. Reverting the commit removes the report. An
item it raised stays in the mailbox and is decided like any other.

### Files touched (estimate)

- `tools/runtime/owner_items.py`
- `tools/runtime/owner_fixture.py`
- `tools/runtime/resume-tick.sh`
- `tools/runtime/README.md`
- `help/runtime.md`
- `memory/project/shell-role.txt`
- `memory/map/generated/symbols.json`

The last two are companions. The tick grows past its row in `memory/project/shell-role.txt`, so the unit writes a widen
record.

### Alternatives rejected

- **The runtime journal's last `stall` line.** It found none of the four real stops, and it has no recovered state.
- **`claude auth status`.** It answered logged out while a session was being served, and it shows no limit.
- **A session name of the tick's own, such as `resume-tick`.** The record door reads the binding of the named session and
  refuses a name that has none.
- **The stopped run's session id.** The post would name a writer that did not write it, on a mail ref the run itself may
  be posting to.
- **A default session id for the whole tick.** It would change what every later step may write, the pick's lease claims
  among them.
- **`readLimitRecord` of `tools/runtime/stall-recorder.js`.** It reads limits alone, inside the session, accepts only a
  record five minutes old or newer, and reads a window that is too short for this use.

## 5. Production-readiness checklist

- security — The transcript is untrusted text. Only a class from a closed set and stamps rendered by this code leave the
  reader. The push goes through the adapter secret scan that every item takes. The post is the node writer's, which the
  record door limits to this node's own mail ref.
- perf / scale — For a healthy run, one python start and at most 1 MiB read per run and tick. For a stopped run, also the
  policy reads and the one bounded mailbox fetch of a duplicate, each tick while it is stopped, and a longer read where
  its errors fill the window. Neither is timed.
- error / empty / loading states — An unreadable file, a window with no assistant record, no transcript, no kit and a
  refused post each print their own line.
- observability — A `session stop —` line in the tick's output on every tick of the stop, and one health event the session
  card counts for 24 hours.
- risks — A stop that ends by itself within minutes still raises its item. Under `remind-then-park` or `wait`, silence
  parks the build of an item nobody answered, as F1 says.
- testing — Five fixture cases, two of which run the whole tick as a scheduler starts it. Nothing of this design was
  prototyped, because the spec writer's session may write no scratch file.
- migration — N/A: no stored shape changes, and an older reader prints the new kind as it prints any other.
- user docs — `help/runtime.md`, in the owner items section and the section on the tick, and `tools/runtime/README.md`.

## 6. Acceptance criteria

Each criterion on a case runs `python tools/runtime/owner_fixture.py --case <name>`, which needs no opt-in. A break is
staged in the worktree and put back. "The item" is a row of `--mail read project`.

- **AC1** — When the first tick of `stopped-tick` runs with no session id, `fxOwn` has an `authentication_failed`
  record, over 300 KB (PINNED 2026-12-23, above the 295 KB the research measured) of idle-wake user records after it, and an `owner: yes` binding whose transcript, that same
  file, has just moved. The tick prints `session stop — fxOwn · authentication_failed · since` and its ordinary `beat`
  row and exits 0. There is one `session-stopped` item for `fxOwn`, one push that names it, and one `session-stopped`
  health event. The marker word is in none of the three.
  Red when: the session id default is taken out of the tick's call, and the post reads `no session id`; or
  `PUSHED_WHILE_PRESENT` is emptied, and the recorder receives nothing; or the window is cut to 256 KiB (PINNED 2026-12-23).
- **AC2** — When the same tick reads `fxLim`, whose last assistant record is a `rate_limit` with a `quotaLimits`, there is
  one item, one push and one health event for `fxLim`, and the `stopped:` line of the item ends in `resets` and that
  record's reset as a UTC stamp.
  Red when: `rate_limit` is taken out of `STOP_ERRORS`, or the reset is not read.
- **AC3** — When `fxOwn` gets one more error record and the second tick of `stopped-tick` runs, it prints
  `already open`, and the counts of items, pushes and health events are those of the first tick. When a normal
  assistant record and then a new error follow, `owner_items.py stopped` raises a second item.
  Red when: the key is the newest error's timestamp, and the second tick raises again; or the key is constant, and the
  new episode raises none.
- **AC4** — When `stopped-cleared` runs `owner_items.py stopped` over a login error that a normal assistant record
  follows, it prints nothing, exits 0 and raises no item. The same file without its last record raises one.
  Red when: the walk looks for any error in the window and not at the newest assistant record.
- **AC5** — When that case runs the verb over a file whose newest main-chain record is a `server_error`, and over one
  where a login error with `isSidechain: true` follows a normal record, neither raises an item.
  Red when: the class test is dropped, or the `isSidechain` test is.
- **AC6** — When that case runs the verb over more than 1 MiB of user records after a login error, and over a path that does
  not exist, each prints `session stop — fxOwn · not read ·` with its reason, exits 0 and raises no item.
  Red when: an empty window reads as a healthy run and prints nothing.
- **AC7** — When the first tick of `stopped-tick` reads `fxHeld` and `fxDone`, it prints their `skip · HELD` and
  `skip · verdict TERMINAL` rows, no `session stop —` line names either, and neither has an item.
  Red when: the call stands above the HELD row, or its verdict test is dropped.
- **AC8** — When `stopped-dry` runs `resume-tick.sh --dry-run` over a STALE run that ends in a login error, the output holds
  `would raise session-stopped (dry-run)` and the `resumed · attempt 1` row. There is no item, no push and no health
  event, and no session is launched.
  Red when: `STALE` is taken out of the verdict test; or the tick does not pass `--dry-run` on, and an item appears.
- **AC9** — When `stopped-turn-end` runs the verb with the owner present and `notify.owner-items = "turn-end-only"`, the
  item is posted and the recorder receives nothing. Under `push-when-away` the same stop is pushed, and a `fork` raised
  beside it is not.
  Red when: the kind test stands above the `turn-end-only` test, or it admits every kind.
- **AC10** — When `stopped-refused` runs the tick over a remote that cannot resolve, it exits 0, prints its `beat` row, one line on
  standard error that holds `session stop — exited 2`, and one `session-stop-unreported` health event.
  Red when: the exit of the verb is not read, and the failed report leaves no trace.
- **AC11** — When `stopped-tick` runs `resume-tick.sh --build fxOwn`, no printed line opens `session stop —`.
  Red when: the report is a step that the early exit of `TOOL-aNarrowedTick-1` does not skip.
- **AC12** — When `grep -c "session-stopped"` runs over `help/runtime.md`, `tools/runtime/README.md`,
  `tools/runtime/owner_items.py` and `tools/runtime/resume-tick.sh`, each count is above zero. In `help/runtime.md` the
  paragraph that names the kind also names `gov-resume-tick` and `point.notification-adapters`, and says that without
  the first nothing is reported and without the second nothing is pushed.
  Red when: a page promises the report on a node that registered neither.

## 7. Gates

The pass legs run after the unit, and the bar once at the end of the build. The held suite
`tools/runtime/resume-tick.test.sh` has the changed tick as its subject and is owed, not run. Its runs hold no
transcript, so the report adds one line on standard error to them. The cases below run in the held leg
`runtime owner fixtures`, and are observed one at a time by `--case`. That leg's declared ceiling is 1200 s (DERIVED from its row in `tools/gate-legs.json`), and its
time with the five new cases is not measured, so the builder adds up the five case times and names the sum in the unit's
record.

`memory hygiene` · `lexicon naming predicates` · `docs` · `python resolver (behaviour + inline parity + idiom ban)` · `runtime owner fixtures` · `runtime session-binding fixtures` · `runtime workspace fixtures` · `commit-keys selftest` · `recall floor` · `recall floor arms`

New arm: tools/runtime/owner_fixture.py · covers AC1 AC2 AC3 AC7 AC11 · the `stopped-tick` case; staged by the session id default taken out, by the push exemption emptied, by a key that is the newest error's stamp, and by the call moved above the HELD row · none
New arm: tools/runtime/owner_fixture.py · covers AC3 AC4 AC5 AC6 · the `stopped-cleared` case; staged by a walk that takes any error in the window, by the class test dropped, and by a silent empty window · none
New arm: tools/runtime/owner_fixture.py · covers AC8 · the `stopped-dry` case; staged by `STALE` taken out of the verdict test · none
New arm: tools/runtime/owner_fixture.py · covers AC9 · the `stopped-turn-end` case; staged by the kind test moved above the `turn-end-only` test · none
New arm: tools/runtime/owner_fixture.py · covers AC10 · the `stopped-refused` case; staged by the verb's exit left unread · none

## 8. Open questions

- **F1** — What does silence do with this item where `run.on-owner-silence` is not `apply-recommendation`? Under
  `remind-then-park` and `wait` an unanswered item parks its build a day later, and the run may have gone on by itself
  long before. (a) Keep the published table, and say so on the help page. (b) Let silence always take the recommendation
  for this kind. Option (b) is not admitted: the table says that both values park every ordinary item, the owner sets
  the key, and an exception would override that choice from inside a report. The default value parks nothing. The
  `strict` preset is the one that sets `remind-then-park`.
  RESOLVED (agent, 2026-12-23, delegated): (a), the published table stands.
  options: (a) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft, from `2026-12-23-prompt-TOOL-aNarrowedTick-1-brief` and
  `2026-12-23-build-TOOL-aNarrowedTick-2-research-login-stop`.
- rev-2 · 2026-12-23 · §4 The stop, The tick, What it does not check, The fixture, Inventory · §5 · AC10 · folds
  `2026-12-23-build-TOOL-aNarrowedTick-2-deviation-1`, `2026-12-23-build-TOOL-aNarrowedTick-2-deviation-2`,
  `2026-12-23-build-TOOL-aNarrowedTick-2-deviation-3`, `2026-12-23-build-TOOL-aNarrowedTick-2-deviation-4` and
  `2026-12-23-build-TOOL-aNarrowedTick-2-deviation-5`: the fixture's tick runs from a copy of the kits and over no
  lease, a failed report logs its exit alone and a posted item logs as posted, a long stop keeps its key, and the
  stopped cases do less by whole ticks and raises. No status, criterion label or criterion number moves.

## 10. Reuse audit

The seam is `raise_owner_item` in `tools/runtime/owner_items.py`, which posts, deduplicates, scans and pushes, and
`run_tick` in `tools/runtime/resume-tick.sh`, which already asks `--liveness` about each run. No existing seam fits the
reading of the stop: a search of `tools/` for `isApiErrorMessage` finds the stall recorder, which reads limits inside
the session, and `tools/runlog/extract.py`, which folds a whole transcript into counts. No reuse scout ran for this
unit, so the evidence is that direct search and the research record.

`gotchas.py --for-paths` over the touched files selects classes that bear on this unit.
`fixture-passes-by-finding-nothing` is answered by the raising twin beside each case that must raise none.
`vacuous-any-over-an-empty-input` is answered by AC6. `two-answers-to-one-question` is answered by taking the verdict and
the path from `--liveness` alone. `staged-break-substitutes-a-synthetic-value` is answered by running the tick with no
session id, as a scheduler does.

`TOOL-dWellOiledMachine-48` owns the owner items, `TOOL-dWellOiledMachine-63` the node writer, and
`TOOL-dWellOiledMachine-81` the reading of a limit record. The recall query of 2026-12-23 answered with this ask, with
`TOOL-aWokenSentinel-4`, which built the stall recorder inside the session, and with `TOOL-aWokenSentinel-12`, which made
a logged-out node kill nothing. None of them tells the owner.

Recall terms used: owner_items raise_owner_item resume-tick stall-recorder isApiErrorMessage quotaLimits rate_limit authentication_failed check_push_due notify.owner-items hold-ceiling node-writer health-log
