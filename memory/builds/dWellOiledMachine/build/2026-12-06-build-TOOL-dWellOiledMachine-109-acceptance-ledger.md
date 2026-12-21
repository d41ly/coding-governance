# TOOL-dWellOiledMachine-109 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-109
**Caused-by:** TOOL-dWellOiledMachine-109

This pass ran no merge bar and no self-test suite, and no gate but the naming lexicon, which it did not need: it
named nothing new. The pass started from base `ea8b3a537`. It writes no product path and edits no other spec: by S2
the rev bump of spec 108 was the spec pass's, and specs 90, 97 and 108 are CLOSED and stay frozen (P19). This pass
observes AC1 to AC3 at HEAD on 2026-12-18 and closes the spec. `<spec N>`, `<AC12 of 108>` and `<slice>` are as the
spec's §6 defines them. Every command below ran from the repository root in Git Bash.

**Evidences:** TOOL-dWellOiledMachine-109
- AC1 — `<AC12 of 108>` piped to `grep -c "grep -c 'tools/runtime/supervise.py'"` printed `1`, to
  `grep -c "grep -c 'tools/memory-tree/door_fixture.py'"` printed `1`, and to `grep -c "grep -c 'supervise.py'"`
  printed `0` (each PINNED 2026-12-18): 108 AC12 greps the two full paths and no bare name.
- AC2 — base half: `git show 05ab0d1f8:<spec 90>` piped to `<slice>` and then to the three counts of the rewritten
  AC12 printed `0`, `0` and `0` (PINNED 2026-12-18), so the rewritten criterion reads red on spec 90 before its AC20
  rewrite. Pass half, folded by M3: `<spec 90>` at HEAD piped the same way also prints `0`, `0` and `0` (PINNED
  2026-12-18), since spec 90 is CLOSED at rev-10 and its AC20 was never rewritten in place. Spec 108's rev-7 (wave 5c,
  `b61fcc264`) moved AC12 onto 97 S1, the AC20 record carried for spec 90 as a supersession, so the pass half is
  observed over the slice AC12 now names: `awk '/^- \*\*S1\*\*/{p=1} /^- \*\*S2\*\*/{p=0} p' <spec 97> | tr '\n' ' '`
  piped to the three counts printed `1`, `1` and `0` (PINNED 2026-12-18).
- AC3 — `grep -c '^\*\*Status:\*\* WONTDO' <spec 92>` printed `1` (PINNED 2026-12-18): unit 92 stays WONTDO, so the
  ordering §8 F1 retired as moot stays moot.

Found while probing, folded by M3 with no criterion moved:
- S2 asks that the rev bump's subject name this unit and not TOOL-dWellOiledMachine-92. The rev bump landed at
  `b1b9c4771` (spec 108 rev-4), whose subject reads "units 109 to 115" and spells no `TOOL-dWellOiledMachine-109`;
  it spells no `TOOL-dWellOiledMachine-92` (count `0`), and carries `Pass: none`. It lands before spec 108's
  amendments of specs 96 and 97 at `c5e8c0b12` (listed in `git log b1b9c4771..HEAD`) and before unit 108's build
  commit `9ad77c65f` (`git merge-base --is-ancestor b1b9c4771 9ad77c65f` exits 0).
- The same 97 S1 slice read at `05ab0d1f8` also prints `1`, `1` and `0` (PINNED 2026-12-18): 97 S1 already spelled
  the two full paths there, so AC12 as moved by 108 rev-7 is green at that base, and its red case is 97 S1's record
  being skipped, not spec 90's AC20. Spec 108 is CLOSED; this is recorded for the close, not adjudicated here.
- §10 cites `build_commit` at `tools/unattended/lib-unattended.sh:1186`; that line number has drifted, and at HEAD
  the function is found by `grep -n "^build_commit()" tools/unattended/lib-unattended.sh` (DERIVED). No criterion
  reads the line.
- Files touched names spec 108 and the build README; spec 108 is CLOSED and frozen and was not written, and the
  README changes only by the build index render.
- The status header read DEFERRED at the pass's start, not INPROGRESS; the pass sets it CLOSED.

Owed to the main loop at the close: no arm is added or moved (spec §7). The gate legs §7 names run at the bar.
