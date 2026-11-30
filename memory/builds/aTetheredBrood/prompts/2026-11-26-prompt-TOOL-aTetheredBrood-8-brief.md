# Brief — TOOL-aTetheredBrood-8: four defects the builders reported in what landed

**Serves:** research TOOL-aTetheredBrood-8
**Caused-by:** TOOL-aTetheredBrood-8

## The prompt

The whole prompt is the record `2026-11-25-prompt-TOOL-aTetheredBrood-1-brief.md`; its passages this unit serves:

> - G3 Clean up: when the owner ends in any way, its whole tree ends within a declared bound without an agent or the owner asking.
> - G4 Tell the truth: what cannot be attributed is counted and named where a session reads it; a blind or broken monitor never reads as clean.

## The brief

### Goal
Close four defects the builders of units 1, 3, 5 and 6 reported in code that landed on this build's branch, none of which they were allowed to edit.

### Items
1. The Git Bash read dies of SIGHUP. Twice on node a, for a minute or two, every read by `owner.py#run_shell` exited 256, with and without CREATE_NO_WINDOW, while a shell running `exit 0` answered. Probed by the main loop on 2026-11-26 (PINNED): a Git Bash child ended by HUP, TERM, KILL and INT gives a native parent 256, 3840, 2304 and 512, and `trap '' HUP` survives one. What sends it is unknown. The body ignores SIGHUP from its first line. While a read is blind nothing is ended, so a blind minute breaks the bound.
2. A target that was already ending when its end was sent reads `denied` in `tether.py#run_end`, so a clean sweep exits 1. Windows refuses a terminate on an exiting process. A refused end whose process the verifying read shows gone is `already gone`; one still there stays `denied`.
3. The `process-monitor census selftest` leg's guard lists neither `procmon-hook.js` nor `process-monitor.template.conf`, which its arms read, so an edit to either alone does not select it.
4. The catalogue leg's guard `skills/` makes the spec-token checker's guards join ask other builds' live specs that name a file under `skills/` to list this leg. Two hits, in other builds' specs, which this build may not edit. Choose, by M3: a guard spelled so that the join admits it while the leg still runs on a change to every shell source the scan reads; or the checker's own waiver door with the reason. State what the pick does not cover.

### Acceptance
Each item has a criterion with its red case: a HUP sent to the read's shell leaves the read answered; a staged exiting target reads `already gone` and the sweep exits 0; the guard names both files; `check-spec-tokens.py` prints no new finding in another build's spec.

### Gates
The spec-format check over the spec; `process-monitor census selftest` and the catalogue leg at the close.

### Non-goals
Any change to what is judged a leftover, to a rule of `derive_ownership`, or to a bound. The cause of the signal, beyond recording that it is unknown.

### Limitations
C1 to C9 of the build's prompt. A figure with a unit carries the word PINNED on its line. No edit under `tools/loop/position.py`, `tools/memory-tree/routed_commits.py`, `tools/run-gates/run-gates.sh`, `tools/unattended/unattended.sh`, or any other build's records.

### Reuse
`owner.py#MSYS_BODY` and `#run_shell`, `tether.py#run_end` and its verifying read, the registry row of each leg, and `leg_factory.py --write`.
