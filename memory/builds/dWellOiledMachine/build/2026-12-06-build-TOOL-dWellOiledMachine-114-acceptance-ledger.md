# TOOL-dWellOiledMachine-114 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-114
**Caused-by:** TOOL-dWellOiledMachine-114

This pass ran no merge bar and no self-test suite, and no gate but the naming lexicon, which it did not need: it
named nothing new. The pass started from base `e3d1313bf`. It writes no product path and edits no other spec: by S2
the rev bump of spec 106 was the spec pass's, and spec 106 is CLOSED and stays frozen (P19). This pass observes AC1 to
AC3 at HEAD on 2026-12-18 and closes the spec. `<spec N>`, `<AC1 of 106>` and `<preamble 97>` are as the spec's §6
defines them. Every command below ran from the repository root in Git Bash.

**Evidences:** TOOL-dWellOiledMachine-114
- AC1 — `<AC1 of 106>` piped to `grep -c "awk '/^## 6"` printed `1`, and piped to `grep -c "p'\" <spec 97>"` printed
  `0` (each PINNED 2026-12-18): 106 AC1's last clause counts the loader over 97's §6 preamble alone, its code span on
  one line, and no whole-file count of `<spec 97>` remains.
- AC2 — `<preamble 97>` piped to `grep -c "sed -n '/^check_amended_before_built() {/,/^}/p'"` printed `1` (PINNED
  2026-12-18), with 106 S2's preamble load and 107 S1's fixture both landed in spec 97 (spec 97 reads CLOSED). Over
  the whole of spec 97 the same count prints `2` (PINNED 2026-12-18), the fixture's copy outside the range, as §4's
  Evidence predicts.
- AC3 — `grep -c '^\*\*Status:\*\* WONTDO' <spec 92>` printed `1` (PINNED 2026-12-18): unit 92 stays WONTDO, so the
  ordering §8 F1 retired as moot stays moot.

Found while probing, folded by M3 with no criterion moved:
- S2 asks that the rev bump's subject name this unit and none of units 91 to 94. The rev bump landed at `b1b9c4771`,
  whose subject reads "units 109 to 115" and spells no `TOOL-dWellOiledMachine-114`; it names none of units 91 to 94,
  and carries `Pass: none`. It lands before spec 106's amendment of spec 97 (`git merge-base --is-ancestor b1b9c4771
  c5e8c0b12` exits 0) and before unit 106's build commit `e3d1313bf` (exits 0).
- §10 cites `build_commit` at `tools/unattended/lib-unattended.sh:1186`; that line number has drifted, and at HEAD
  the function is found by `grep -n "^build_commit()" tools/unattended/lib-unattended.sh` (DERIVED). No criterion
  reads the line.
- Files touched names spec 106 and the build README; spec 106 is CLOSED and frozen and was not written, and the
  README changes only by the build index render.
- The status header read DEFERRED at the pass's start, not INPROGRESS; the pass sets it CLOSED.

Owed to the main loop at the close: no arm is added or moved (spec §7). The gate legs §7 names run at the bar.
