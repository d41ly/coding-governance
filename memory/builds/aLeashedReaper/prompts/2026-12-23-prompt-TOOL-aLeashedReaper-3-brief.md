# Brief — aLeashedReaper unit 3: the session watchers share one process scan

**Serves:** research TOOL-aLeashedReaper-3
**Caused-by:** TOOL-aLeashedReaper-3

## The prompt

> Yes, build it

## The brief

### Goal
With many watchers of one repository, about one full process scan runs per tick instead of one per watcher, and what gets ended is
unchanged.

### Items
1. The Git Bash half of a watcher's tick comes from a scan one watcher took and left for the others.
2. The read right before anything is ended stays the watcher's own.
3. A watcher that can use no shared scan reads for itself.

### Acceptance
- Scans per tick and cores are measured with 1, 5 and 15 watchers, before and after, in scratch repositories.
- The same processes are ended as before, and the processes of living owners stay.
- Each safety case below is seen red with its guard taken out.

### Gates
The legs guarded by the files the unit touches, through `tools/run-gates/pass-legs.sh`, then the full bar once at the end.

### Non-goals
- Any change to the mode, bound, tick or grace values.
- Any change that makes the leak check easier to pass.
- Sharing the scan with `sweep`, `status`, `owner.py --print`, `residue` or the leak check.
- Restarting a watcher of a live session, and any landing.

### Limitations
- One shared scan never counts as the two reads a grace apart.
- A scan carries when it was taken. One too old, partial, unreadable or from a read that ended blind is not used.
- A dead or hung scanner never leaves the others without a reading.
- Process ids are paired with their start times.
- The shared file is written whole or not at all, and holds only what the scan prints today.
- Every process a test ends is one the test started.

### Reuse
`write_record` and `read_record` in `tools/process-monitor/tether.py`, `parse_msys_identities` in `tools/process-monitor/owner.py`,
and the rule of `read_identities` that a row nobody can vouch for is unread. The concept test is in
`memory/builds/aLeashedReaper/build/2026-12-23-build-TOOL-aLeashedReaper-3-research-shared-scan.md`.

## Drawn from the session

> with N watchers of one repository, about one /proc scan runs per tick, not N, and what gets ended is unchanged
— agent, 2026-12-23, the message of the session that started this one

## Owner confirmation

Asked: Shall I have the watchers share one scan instead of each running their own?
Answer: Yes, build it
