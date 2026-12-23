# Brief — aLeashedReaper: the fold of the closing review into the run-owned end and the start limit

**Serves:** research TOOL-aLeashedReaper-1
**Caused-by:** TOOL-aLeashedReaper-1

## The prompt

> 5 minutes (Recommended)

## The brief

### Goal
Each item of the closing review's round 1 is cured in the unit it lands in, so no process is ended without all four proofs, and the
start limit no longer stops a healthy run.

### Items
1. H1 and M2. `remove_group_residue` in `tools/run-gates/run-gates.sh` sends no `taskkill`. It keeps its three rounds of `kill -9` and
   says what is left. When something is left, `runleg` makes the one bounded `tether.py residue` call a second time, through one function
   that the bar's start uses too. That verb pins the process and asks all four proofs. The health line for the group stays.
2. H2 and M1. In `cmd_residue` a process whose msys parent id names any msys process listed in the same read, a partial row included, has
   a live parent, with no test of ages. A parent id of 1, or of no listed process, stays as it is.
3. H4. The owner answered on 2026-12-23: the start limit is 5 minutes. `PASS_START_LIMIT_SECONDS` is 300, and its comment, the help page,
   the README and the script header say so where they state a figure.
4. H5. Arm 14h4 restores the fixture's `pass_legs.py` before the case that runs the real runner.
5. M3. The interrupt trap of `tools/run-gates/pass-legs.sh` is bounded by the same steps `remove_unstarted_run` takes; both use one
   function.
6. M4. `read_script` reads a path in a scratch copy under this repository's common directory, `<common>/<name>.<digits>/…`, as this
   repository's script even when the file is gone, since a pass-leg run at a commit executes its legs from such a copy and then removes it.
   Any other deleted script joins the list of what the verb does not reach.
7. L1. A conf that assigns no `PROCMON_OWNER_` key gets one line and exit 0. A partial or bad conf is still refused.
8. L3. The help page says the command needs the session that ran the bar, or `--cause run:<slug>`.
9. `python3` joins the interpreter images, with its limit line removed: the resolver of this repository answers `python3.exe`, so a wedged
   python leg was out of reach, and the ruling names the script and not the interpreter.
10. The two names the lexicon leg reds on: `judge` in `tools/process-monitor/selftest.py`, and the `kill` stub in
    `tools/run-gates/run-gates.test.sh`, which goes with item 1's arm.
11. The missing arms: H3, M5, M6, M7 and L2, each as the review's fix states it, with floors and skip counts moved to match. H3 drives
    `cmd_residue` with its reads and its end stubbed, one case per guard and one control that is ended.

### Acceptance
- With `kill` made a no-op, a group member that outlives the rounds is named, and the second residue call ends it when it is the run's own.
- A child whose live parent has called `exec` is alive after the verb and is no candidate. A true orphan of the run is still ended.
- TERM to a wrapper whose runner waits on a long foreground child gives 143 inside the grace, and neither process is left.
- A leftover of a removed scratch copy with a matching record is ended, and one without is named.
- `python tools/lexicon/lexicon.py` exits 0.
- Each new python arm of the verb was seen red with its guard removed, over stubs and never over the live process table.

### Gates
`lexicon naming predicates` · `memory hygiene` · `shell hygiene (a fork spent on builtin work)` · `portability (shell lines only shrink)` · `docs`

### Non-goals
- Any other item, any new switch, and any wider reach of the kill than these lines state.
- Running a held suite, a bar or the pass-leg wrapper: the main loop does that.

### Limitations
- A kill, a signal or a suspend goes only to a process the probe itself started and whose id it recorded.
- A departure from the spec is a deviation record: items 1, 3, 6 and 9 each owe one.

### Reuse
`memory/builds/aLeashedReaper/reviews/2026-12-23-review-TOOL-aLeashedReaper-1-diff-review-round1.md` holds each finding with its fix.

## Drawn from the session

> 5 minutes (Recommended)
— owner, 2026-12-23, on the start limit

## Owner confirmation

Asked: Your ruling of 22 December says a quick-check run fails when no check starts within two minutes. On today's busy machine, 3 of the 8 healthy quick-check runs needed 121, 145 and 162 seconds to start their first check, so they would have been stopped as stuck. How long should the limit be?
Answer: 5 minutes (Recommended)
