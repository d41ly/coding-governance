# Brief — TOOL-aTetheredBrood-41: a Git Bash read that dies part-way resumes after its last whole record

**Serves:** research TOOL-aTetheredBrood-41
**Caused-by:** TOOL-aTetheredBrood-41

## The prompt

The whole prompt is the record `2026-11-25-prompt-TOOL-aTetheredBrood-1-brief.md`; its passage this unit serves:

> - D2 The catalogue is a permanent gate leg.

## The brief

### Goal
`owner.py`'s Git Bash identity read survives a reader that dies part-way through its walk of `/proc`, as it does inside every full bar on node a. Candidate F4 of `build/2026-11-28-build-TOOL-aTetheredBrood-40-1-research.md` is the design.

### Evidence
The research record above. Inside the runner, a shell reading every `/proc/<pid>/environ` in one loop exits 256 part-way. The records it printed before it died are whole. No single target kills it, and the death does not reproduce on demand outside a full bar. Both close bars of 2026-11-27 read every leak shape blind on it, and the one retry already in the read lost on every start.

### Items
1. When the read's shell exits before its end line, keep every whole record it printed. Start a new read that walks only the rows after the last whole one. The row the dead read was on reads unread, so it is UNSURE, never judged. The body names the row before it reads that row's environ, so the row it died on is known exactly. The resumes are bounded, and a read past its bound stays blind and names why, as now.
2. A staged arm in the census selftest, in the way `test_a_shell_read_survives_sighup` stages its hangups, with a shell function that clears the HUP trap and signals itself on its Nth environ read:
   - one death mid-walk: every row before and after it has an identity, and the row it died on reads unread;
   - deaths past the bound: the read is blind and names the bound;
   - no death: the read is as it is now.
   Each row is seen red over a copy without the resume.

### Acceptance
- Item 2's rows each read their want over the landed file, and red over the copy without the resume.
- A row the reader died on is never given an identity it did not read, so no verdict moves from UNSURE to one that ends a process.

### Gates
The spec-format check; the census selftest and the `leak shapes (every leftover ends within its bound)` leg at the close.

### Non-goals
- Any change to how a row is judged once read.
- The Windows read.
- The runner.
- Any other unit's spec.

### Limitations
C1 to C9 of the build's prompt. A figure with a unit carries PINNED or DERIVED on its line.

### Reuse
`read_msys_identities`, `run_shell` and `HUP_EXIT` in `owner.py`; `test_a_shell_read_survives_sighup`'s staging.
