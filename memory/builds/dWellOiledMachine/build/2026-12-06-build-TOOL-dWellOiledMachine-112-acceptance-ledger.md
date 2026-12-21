# TOOL-dWellOiledMachine-112 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-112
**Caused-by:** TOOL-dWellOiledMachine-112

This pass ran no merge bar and no self-test suite, and no gate but the naming lexicon, which it did not need: it
named nothing new. The pass started from base `1ea0eeaf0`. It writes no product path and edits no other spec: by S4
the rev bump of spec 108 was the spec passes', and specs 92, 97, 98 and 108 are CLOSED or WONTDO and stay frozen
(P19). This pass observes AC1 to AC3 at HEAD on 2026-12-18 and closes the spec. `<spec N>` is as the spec's §6
defines it. Every command below ran from the repository root in Git Bash.

**Evidences:** TOOL-dWellOiledMachine-112
- AC1 — over `<spec 108>`, `grep -c "^### Fixture"`, `grep -c "^- \*\*AC23\*\*"`, `grep -c "testing — AC1 to AC23"`
  and `grep -c "the pass runs AC1 to AC23"` each printed `1` (PINNED 2026-12-18). The script AC23 cuts from
  spec 108's `### Fixture` is line for line the script in this spec's §4 (`diff` of the two `/^eval/,/run unamended$/`
  slices printed nothing, PINNED 2026-12-18), which is S1's "verbatim".
- AC2 — `sed -n '/^### Fixture/,/^### /p' <spec 108> | sed -n '/^eval/,/run unamended$/p;/run unamended$/q' | bash`
  printed `ordered [] old 0`, `late [] old 0` and `unamended [94] old 1`, exited 0 in about 10 seconds, and left no
  `abb108.*` directory under `%TEMP%` (PINNED 2026-12-18). Liveness: the `unamended` history reads red, `[94]` from
  AC21's loop and `old 1` from the single call, so the predicate can read a negative and the empty lists of
  `ordered` and `late` are not an empty population.
- AC3 — `grep -c '^\*\*Status:\*\* WONTDO' <spec 92>` printed `1` (PINNED 2026-12-18): unit 92 stays WONTDO, so the
  ordering §8 F1 retired as moot stays moot.

Found while probing, folded by M3 with no criterion moved:
- S4 asks that the rev bump's subject name this unit and none of TOOL-dWellOiledMachine-90 to -94. The fixture and
  AC23 entered spec 108 at `b1b9c4771` and its counts moved to wave 5a's at `1244c2ad8` (`git log -S` over spec
  108). The first subject reads "units 109 to 115", naming this unit by range; neither message spells
  `TOOL-dWellOiledMachine-112` or any of `TOOL-dWellOiledMachine-90` to `-94`, and each carries `Pass: none`
  (PINNED 2026-12-18). Spec 108's Edges and revision log name this unit and finding 29. Both land before unit 108's
  build commit `9ad77c65f` (`git merge-base --is-ancestor` exits 0 for both). Spec 108 is CLOSED and frozen, so the
  clause is read as met.
- §5's perf line measures 33 to 64 seconds (2026-10-27) and AC2's cost says about a minute; this run took about
  10 seconds. No criterion reads the time.
- §10 cites `build_commit` and `build_fixture` by line numbers that have drifted; at HEAD they are found by
  `grep -n "^build_commit()" tools/unattended/lib-unattended.sh` and
  `grep -n "def build_fixture" tools/memory-tree/routed_commits.py` (DERIVED). No criterion reads the lines.
- Files touched names spec 108 and the build README; spec 108 is CLOSED and frozen and was not written, and the
  README changes only by the build index render.
- The status header read DEFERRED at the pass's start, not INPROGRESS; the pass sets it CLOSED.

Owed to the main loop at the close: no arm is added or moved (spec §7). The gate legs §7 names run at the bar.
