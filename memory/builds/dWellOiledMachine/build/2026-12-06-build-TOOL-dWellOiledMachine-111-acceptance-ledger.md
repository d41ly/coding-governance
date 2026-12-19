# TOOL-dWellOiledMachine-111 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-111
**Caused-by:** TOOL-dWellOiledMachine-111

This pass ran no merge bar and no self-test suite, and no gate but the naming lexicon, which it did not need: it
named nothing new. The pass started from base `4fd9a2225`. It writes no product path and edits no other spec: by S2
the rev bump of spec 108 was the spec passes', and specs 92, 97, 98 and 108 are CLOSED or WONTDO and stay frozen
(P19). This pass observes AC1 to AC3 at HEAD on 2026-12-18 and closes the spec. `<spec N>` and `<AC21 of 108>` are as
the spec's §6 defines them, and the predicate is loaded by
`eval "$(sed -n '/^check_amended_before_built() {/,/^}/p' <spec 98>)"`, as spec 98's §6 states. Every command below
ran from the repository root in Git Bash.

**Evidences:** TOOL-dWellOiledMachine-111
- AC1 — `<AC21 of 108>` piped to
  `grep -c 'for n in 94; do check_amended_before_built 97 108 $n || echo $n; done'` printed `1`, and piped to
  `grep -c "97 108 94"` printed `0` (PINNED 2026-12-18). AC21 checks spec 97's amendment by the loop, narrowed to
  unit 94 by §8 F1, and by no single call.
- AC2 — `for n in 94; do check_amended_before_built 97 108 $n || echo $n; done` printed nothing (PINNED 2026-12-18).
  The predicate resolves the amendment of spec 97 to `c5e8c0b12` (waves 4b and 4c) and unit 94's build commits are
  `25001f26b` and `7155164ce`; `git merge-base --is-ancestor c5e8c0b12 <each>` exits 0 for both (DERIVED).
  Liveness: the same loop over `90 91 93` printed `90`, `91` and `93` (PINNED 2026-12-18), the red §8 F1 predicted
  for the units built before the amendment, so the predicate can read a negative and AC2's empty output is not an
  empty population.
- AC3 — `grep -c '^\*\*Status:\*\* WONTDO' <spec 92>` printed `1` (PINNED 2026-12-18): unit 92 stays WONTDO, so the
  ordering §8 F2 retired as moot stays moot.

Found while probing, folded by M3 with no criterion moved:
- S2 asks that the rev bump's subject name this unit and none of TOOL-dWellOiledMachine-90 to -94. AC21's loop
  entered spec 108 at `b1b9c4771` and was narrowed to unit 94 at `1244c2ad8` (`git log -S` over spec 108). The first
  subject reads "units 109 to 115", naming this unit by range; neither message spells `TOOL-dWellOiledMachine-111`
  or any of `TOOL-dWellOiledMachine-90` to `-94`, and each carries `Pass: none` (PINNED 2026-12-18). Spec 108's
  revision log names this unit. Both land before unit 108's build commit `9ad77c65f`
  (`git merge-base --is-ancestor` exits 0 for both). Spec 108 is CLOSED and frozen, so the clause is read as met.
- §10 cites `build_commit` by a line number that has drifted; at HEAD the function is found by
  `grep -n "^build_commit()" tools/unattended/lib-unattended.sh` (DERIVED). No criterion reads the line.
- Files touched names spec 108 and the build README; spec 108 is CLOSED and frozen and was not written, and the
  README changes only by the build index render.
- The status header read DEFERRED at the pass's start, not INPROGRESS; the pass sets it CLOSED.

Owed to the main loop at the close: no arm is added or moved (spec §7). The gate legs §7 names run at the bar.
