# TOOL-dWellOiledMachine-110 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-110
**Caused-by:** TOOL-dWellOiledMachine-110

This pass ran no merge bar and no self-test suite, and no gate but the naming lexicon, which it did not need: it
named nothing new. The pass started from base `4b2f993db`. It writes no product path and edits no other spec: by S4
the rev bump of spec 108 was the spec pass's, and specs 92, 97 and 108 are CLOSED or WONTDO and stay frozen (P19).
This pass observes AC1 to AC3 at HEAD on 2026-12-18 and closes the spec. `<spec N>` and `<X of N>` are as the
spec's §6 defines them: the bullet from its column-0 `- **X**` label to the next column-0 `- **` label or heading,
flattened with `tr -s '\n ' ' '`. Every command below ran from the repository root in Git Bash.

**Evidences:** TOOL-dWellOiledMachine-110
- AC1 — `<AC22 of 108>` piped to `grep -c "AC1 of spec 97"` printed `1` and to
  `grep -c "printed 0 on spec 90 as committed at 05ab0d1f8"` printed `1`; `<S13 of 108>` piped to the second pattern
  printed `1`; `<S12 of 108>` and `<S13 of 108>` piped to `grep -c "AC22"` each printed `1` (each PINNED 2026-12-18).
  Spec 108 has a criterion reading spec 97, and S13 spells its §4 line.
- AC2 — base half: over `git show 05ab0d1f8:<spec 97>`, `<AC1 of spec 97>` piped to `grep -cF "tr '\n' ' '"`
  printed `0`, to `grep -c "grep -c 'tools/memory-tree/door_fixture.py'"` printed `0`, and the §4 awk slice
  flattened and piped to `grep -c "printed 0 on spec 90 as committed at 05ab0d1f8"` printed `0` (PINNED 2026-12-18).
  Pass half: the same three counts over `<spec 97>` at HEAD printed `1`, `1` and `1` (PINNED 2026-12-18), after spec
  108's amendments of spec 97 landed (`c5e8c0b12`, waves 4b and 4c). AC22 reads red before S12 and S13 were applied.
- AC3 — `grep -c '^\*\*Status:\*\* WONTDO' <spec 92>` printed `1` (PINNED 2026-12-18): unit 92 stays WONTDO, so the
  ordering §8 F1 retired as moot stays moot.

Found while probing, folded by M3 with no criterion moved:
- S4 asks that the rev bump's subject name this unit and not TOOL-dWellOiledMachine-92. AC22 entered spec 108 at
  `b1b9c4771` (`git log -S"AC22"` over spec 108), whose subject reads "units 109 to 115" and whose message spells
  `TOOL-dWellOiledMachine-110` zero times and `TOOL-dWellOiledMachine-92` zero times (PINNED 2026-12-18); its §9 line
  names this unit, and it carries `Pass: none`. It lands before spec 108's amendments of spec 97 at `c5e8c0b12` and
  before unit 108's build commit `9ad77c65f` (`git merge-base --is-ancestor` exits 0 for both).
- S1's sentence landed in spec 97's §4 as "... before 97 S1's rewrite (S1, AC1).", a parenthetical before the period
  that S1's spelling lacks; the phrase AC22 counts is intact, so no criterion reads the difference.
- §10 cites `build_commit` by a line number that has drifted; at HEAD the function is found by
  `grep -n "^build_commit()" tools/unattended/lib-unattended.sh` (DERIVED). No criterion reads the line.
- Files touched names spec 108 and the build README; spec 108 is CLOSED and frozen and was not written, and the
  README changes only by the build index render.
- The status header read DEFERRED at the pass's start, not INPROGRESS; the pass sets it CLOSED.

Owed to the main loop at the close: no arm is added or moved (spec §7). The gate legs §7 names run at the bar.
