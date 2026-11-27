# Revision brief — TOOL-aTetheredBrood-1, what its builder's probes found before building

**Serves:** research TOOL-aTetheredBrood-1
**Caused-by:** TOOL-aTetheredBrood-1

## The prompt

The whole prompt is the record `2026-11-25-prompt-TOOL-aTetheredBrood-1-brief.md`; its passage this unit serves:

> - D2 The catalogue is a permanent gate leg with a declared ceiling, within the bar's budget, so a new leak shape in gov's scripts turns it red.

## The brief

### Goal
The builder returned without a commit, verbatim, every live figure PINNED to node a on 2026-11-25:

> DIVERGENCE: TOOL-aTetheredBrood-1 rev-2 cannot be built as written. I probed every claim before any product edit and changed no repository path. Findings 1 to 4 block the build. Findings 5 to 9 are smaller; fold them in the same revision. Every live figure below was observed on node a on 2026-11-25.
>
> (1) Section 4, "The scan", against AC10.
> - The vocabulary says `py-breakaway` is covered by no row, "so the first use in a gov script is red". tools/process-monitor/tether.py's detached start (landed by unit 3, after the base the counts were taken on) uses `subprocess.CREATE_BREAKAWAY_FROM_JOB`. tether.py is in the population of S8, so `--scan` on the tree exits 1 and AC10's exit 0 is impossible.
> - An AST read of every tracked Python source under tools/, skills/ and .githooks found this as the only use of an uncovered `py-` word. A grep found no use of the other uncovered words.
> - The spec must either move `py-breakaway` to the covered words and name the row that claims it, such as `native-detached` or a new row, or state a declared exemption for the watcher's own start.
> - It should also say that `py-fork` is the attribute of `os` alone, because breakpoints.py and deviation_join.py hold unrelated names `fork`. And `start_new_session` in gov is mostly a dict key, in loop_lib.py, loop_witness.py (twice) and regen.py. A keyword-only AST read finds 1 of the 5.
>
> (2) Section 4, "The safety cases": the named guard does not turn 5 of the 14 cases red under one exact edit. Each row below was run as a live fixture and judged by a broken copy with `sweep --dry-run`.
> - `sibling-session`: removing rule 3 names nothing, because authority still spares the process. One edit that works is `return ALIVE if row["start"] == start else GONE` to `return GONE` in owner.py, which removes rule 3's operand and the own-session rule together. All 5 processes were then named.
> - `owner-alive`: removing rule 3 never makes the native grandchild a target, because 7b on its Git Bash parents, 7c and step 2 hold it. One edit that works is `at = derive_owner_state(table, record["owner_pid"], record["owner_start"]) if record else None` to `at = GONE if record else None`, with `--session`.
> - `unregistered-session`: removing rule 1's test names nothing, because the row falls to 8a with no owner. One edit that works replaces the two-line `pair = [r for r in sessions if r["session"] == ident["session"] and r["owner_pid"] == ident["owner_pid"]]` with `pair = list(sessions)`.
> - `outside-roots`: same cause. One edit that works makes the early `return None, False` of derive_record return `max(sessions, key=lambda r: r["owner_start"], default=None), False`.
> - `reused-owner-pid`: dropping the creation-time comparison only spares processes, so it names nothing. One arrangement that works: a live process registered under the session, an archived record of the same session and pid with an older start, and the edit `return max(mine, key=lambda r: r["owner_start"]), False` to `min`.
> - `reused-target-pid`: removing the first check in run_end still answers `reused`, because run_one re-reads the start. One edit that works is in WindowsPin.read_start, `return owner.read_start(self.handle)` to `return __import__("unittest.mock").mock.ANY`. The healthy kit answered reused and the process lived; the broken copy ended it. POSIX needs its own text, in PosixPin.read_start.
> - The other 8 breaks worked as the spec names them, and each old text occurs exactly once: live-background-call 7b, older-live-call 7c, other-repository, graphical-program, kept-name, nohup-live-session, listener, kept-descendant.
> - The spec must define "names the protected process" as a dry-run line whose reason is `dry run`, meaning a target. The healthy sweep already prints the `older-live-call` process as UNSURE under `--session`.
>
> (3) Section 4, "The runner", step 2: the fake owner must NOT carry the session id in its own environment; only its calls may. With it, the owner row reaches rule 2 as KEPT, and step 2 of the judgement protects its whole tree. The working breaks above for sibling-session, owner-alive and reused-owner-pid then named nothing.
>
> (4) Section 4, shape `kill-shell-only`, verdict LEFTOVER.
> - Ending the started process, which is Git's bin/bash.exe wrapper and what the research run ended, leaves 4 processes that read LIVE by rule 7b while the session lives. Nothing would end them inside the bound.
> - Ending the call's session leader, the usr/bin/bash child, leaves 3 that read LEFTOVER by 7d.
> - The spec must say `kill-shell` ends the leader and not the wrapper. Otherwise it must state `alive` LIVE and end the session too.
>
> (5) Section 4, "The runner", step 1 says two conf keys are set. `kept-name` needs a third, PROCMON_KEEP.
>
> (6) Data model and post-merge row. `alive` is "the verdict expected while the session still lives", yet `post-merge-detached` states LIVE after its session ends. The field needs wording that covers both. For the exit, hang-stop, stop and kill-shell rows it should say that `alive` equals `verdict`.
>
> (7) Safety-case order. The watcher prunes a gone owner's record once the bound has passed and no verdict names it (`run_pass` and `remove_spent`). A broken copy run after the bound then has no record to name by. The spec must say the runner keeps a copy of the records and restores them before the dry run, with the fixture's watcher ended first, or that the break runs before the bound. For `kept-descendant` the control is the LEFTOVER parent itself, so parent and child are both replanted.
>
> (8) Truth case `planted-counts` and AC9. Three leftovers, one kept and one unsure never read as 3/1/1 before they are ended. `derive_counts` puts an un-ended leftover into unsure, so `sweep --dry-run` and `status` both answered found 5 = ended 0 + kept 1 + unsure 4, the three leftovers carrying the reason `dry run` or `in its grace`. The spec must state 0, 1 and 4 with three of the four named as leftovers. A fifth process carrying PROCMON_OWNERS with a live unregistered launcher gives the one true unsure, rule 4d, with no extra oracle member. `heartbeat-missing` should also say the heartbeat file is removed and the record aged, or accept the stale line, since an ended watcher with its file left reads `stale`.
>
> (9) Files touched (estimate) omits the build's generated README.md, the spec's own header and the acceptance ledger. The dispatch covers the last two and not README.md.

### Items
1. Findings 1 to 4, which block: the scan's vocabulary, the five safety breaks, the fake owner's environment, and `kill-shell-only`. Take the edit each finding says worked, as observed, in each case stating which landed guard it removes.
2. `py-breakaway`: a covered word claimed by `native-detached`, whose fixture starts its child with the same flag where the job admits it, since the watcher's own start uses it and ends by its own life.
3. Findings 5 to 9: the third conf key, the field's wording, the order of a break against pruning, the counts as they read, and the write set. The generated build README is rendered by the pass.
4. The `leaks` values the builder observed replace every UNVERIFIED one, `setsid` and `native-new-session` excepted.

### Acceptance
Spec 1 carries a rev bump and a revision-log line naming this record and passes the spec-format check. No safety case loses its protected process, its control or its break, and T3 keeps every case the prompt names.

### Gates
The spec-format check over the spec.

### Non-goals
Any other change of design, scope or acceptance; any code; any other unit's spec.

### Limitations
C1 to C9 of the build's prompt. A figure with a unit carries the word PINNED on its line.

### Reuse
The landed kit at the branch's head: `owner.py`, `tether.py`, `leak-rows.js`, `wait.py`.
