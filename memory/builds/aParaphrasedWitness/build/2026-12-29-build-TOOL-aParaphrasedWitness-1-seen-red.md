# TOOL-aParaphrasedWitness-1 — the arm this build saw red, then green

**Serves:** journal TOOL-aParaphrasedWitness-1
**Caused-by:** TOOL-aParaphrasedWitness-1

The main loop took these readings on node a, in a throwaway clone at the commit the line names. The arm `check_kickoff_facts_moved` was
called by its own function, and no suite and no merge bar ran. Each break was put into the clone's
`tools/govkit/steps/kickoff_facts_moved.py`, the arm read red, and it read green with the break taken back out.

- The comparison of the facts' text put back in the witness: the case `moved` fails.
- The step id left the predecessor's: `fresh`, `moved`, `stopped`, `early`, `edited` and `added` each fail.
- The take-over not called: `stopped` and `early` fail.
- The manifest condition of the take-over removed: `added` alone fails.
- That condition weakened to the hash test the other paths take: no case fails. A finished up whose files nobody touched since would then be
  taken over, and the re-run writes the bytes those files already hold.

**Evidences:** TOOL-aParaphrasedWitness-1

- seen-red — `govkit selftest` — red `a780879c` — green `a780879c` — in `tools/govkit/steps/kickoff_facts_moved.py`, one at a time: the text comparison back in the witness, the predecessor's step id kept, the take-over not called, its manifest condition removed
