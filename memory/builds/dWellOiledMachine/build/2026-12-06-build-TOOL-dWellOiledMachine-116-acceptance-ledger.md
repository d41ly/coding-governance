# TOOL-dWellOiledMachine-116 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-116
**Caused-by:** TOOL-dWellOiledMachine-116

This pass ran no merge bar and no self-test suite, and no gate but the naming lexicon, which it did not need: it
named nothing new. The pass started from base `f812ebeba`. It writes no product path and edits no other spec: by S2
the rev bump of spec 115 was the spec passes', and specs 108 and 115 are CLOSED and stay frozen (P19). This pass
observes AC1 to AC3 at HEAD on 2026-12-18 and closes the spec. `<spec N>` and `<X of spec N>` are as the spec's §6
defines them: the bullet sliced from its label to the next column-0 `- **` label or heading, flattened with
`tr -s '\n ' ' '`. Every command below ran from the repository root in Git Bash.

**Evidences:** TOOL-dWellOiledMachine-116
- AC1 — `<AC4 of spec 115>` piped to `grep -c 'grep -c "tools/runtime/supervise.py"'` printed `1`, to
  `grep -c 'grep -c "error-unmatch supervise.py"'` printed `1`, and to
  `grep -c 'grep -c "error-unmatch supervise.py door_fixture.py"'` printed `0` (PINNED 2026-12-18). AC4's second
  clause reads as S1 states it, the bare pathspec string gone.
- AC2 — `git show 63dbec5e8:<spec 108>` sliced to AC8 and flattened, piped to `grep -c` over
  `tools/runtime/supervise.py`, `tools/memory-tree/door_fixture.py`, `only a file at the repository root` and
  `error-unmatch supervise.py`, printed `0`, `0`, `0` and `1`; over `<AC8 of spec 108>` at HEAD the same four
  printed `1`, `1`, `1` and `0` (PINNED 2026-12-18). Liveness: the base reading is the red one, so the rewritten
  clause can read a negative and tells S6 applied from S6 absent.
- AC3 — `awk '/^## 9\./{p=1;next} /^## 10\./{p=0} p' <spec 115> | tr -s '\n ' ' ' | grep -c "TOOL-dWellOiledMachine-116 (finding 1:"`
  printed `1` (PINNED 2026-12-18): spec 115's revision log records this unit's amendment.

Found while probing, folded by M3 with no criterion moved:
- S2's route: the amendment entered spec 115 at `26dbb147a` (`git log -S "TOOL-dWellOiledMachine-116 (finding 1:"`
  over spec 115), whose subject reads "units 116 to 121", naming this unit by range, spells none of
  `TOOL-dWellOiledMachine-90` to `-94`, and carries `Pass: none` (PINNED 2026-12-18). It lands before S6 reached
  spec 108 at `b1b9c4771` (`git log -S "only a file at the repository root"` over spec 108) and before unit 108's
  build commit `9ad77c65f` (`git merge-base --is-ancestor` exits 0 for both), and after unit 90's build
  `cd9a7e690` (exits 1), which is the ordering §8 F1 records and settles by AC3's rewrite.
- Files touched names spec 115 and the build README; spec 115 is CLOSED and frozen and was not written, and the
  README changes only by the build index render.
- §10 cites `build_commit` as `tools/unattended/lib-unattended.sh:1186`, which has drifted; at HEAD it is found by
  `grep -n "^build_commit()" tools/unattended/lib-unattended.sh` (DERIVED). No criterion reads the line.
- The status header read DEFERRED at the pass's start, not INPROGRESS; the pass sets it CLOSED.

Owed to the main loop at the close: no arm is added or moved (spec §7). The gate legs §7 names run at the bar.
