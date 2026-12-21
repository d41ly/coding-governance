# TOOL-dWellOiledMachine-125 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-125
**Caused-by:** TOOL-dWellOiledMachine-125

This pass ran no merge bar and no self-test suite, and no gate but the naming lexicon, which it did not need: it
named nothing new. The pass started from base `060039cd9`. It writes no product path and edits no other spec: by S4
the rev bump of spec 121 was the spec passes', and specs 97 and 121 are CLOSED and stay frozen (P19). This pass
observes AC1 to AC3 at HEAD on 2026-12-18 and closes the spec. `<spec N>`, `<X of spec N>` and `<§K of spec N>` are
as the spec's §6 defines them; a bullet is sliced from its label to the next column-0 `- **` label or heading and
flattened with `tr -s '\n ' ' '`. Every command below ran from the repository root in Git Bash.

**Evidences:** TOOL-dWellOiledMachine-125
- AC1 — `<§4 of spec 121>` piped to `grep -c "whose files, .the supervisor and the door fixture"` printed `1`,
  `<S2 of spec 121>` piped to `grep -c "finding 2 of the round-7 promotions audit"` printed `1`, and
  `<AC1 of spec 121>` piped to `grep -c "door fixture, .supervise.py."` printed `1` (PINNED 2026-12-18). Liveness:
  over `git show fe079c7c5^:<spec 121>` and `git show 454dbf8d7:<spec 121>` the same three greps printed `0`, `0`
  and `0` (PINNED 2026-12-18), so the criterion reads red on the 121 that left 97 AC1's files bare.
- AC2 — `<AC1 of spec 97>` piped to `grep -c "door fixture, .supervise.py."` printed `0`, and to
  `grep -o "'tools/runtime/supervise.py' 'tools/memory-tree/door_fixture.py'" | grep -c .` printed `2`
  (PINNED 2026-12-18). Over `git show 454dbf8d7:<spec 97>` sliced to AC1 the same way the bare phrase counted `1`
  and the pair `0` (PINNED 2026-12-18), as the criterion states; over `fe079c7c5^` the same, `1` and `0`
  (PINNED 2026-12-18). Both paths are tracked at HEAD: `git ls-files --error-unmatch` over the two exits 0
  (PINNED 2026-12-18), so the walk opens files the root holds.
- AC3 — `awk '/^## 9\./{p=1;next} /^## 10\./{p=0} p' <spec 121> | tr -s '\n ' ' ' | grep -c "TOOL-dWellOiledMachine-125 (finding 2:"`
  printed `1` (PINNED 2026-12-18): spec 121's revision log records this unit's amendment; at `fe079c7c5^` it printed
  `0` (PINNED 2026-12-18).

All probes together, over HEAD and two earlier revisions, ran in 2 s of wall time (PINNED 2026-12-18).

Found while probing, folded by M3 with no criterion's intent moved:
- S4's route: the amendment entered spec 121 at `fe079c7c5` (`git log -S "TOOL-dWellOiledMachine-125 (finding 2:"`
  over spec 121), whose subject reads "units 122 to 126", naming this unit by range, spells none of
  `TOOL-dWellOiledMachine-90` to `-94`, touches spec 121, and carries `Pass: none` (PINNED 2026-12-18). It lands after
  unit 90's build `cd9a7e690` (`git merge-base --is-ancestor cd9a7e690 fe079c7c5` exits 0), so it did not precede
  the first code pass as S4 states; that is the ordering §8 F1 records and settles by AC3's rewrite.
- Files touched names spec 121 and the build README; spec 121 is CLOSED and frozen and was not written, and the
  README changes only by the build index render.
- §10 cites the ordering predicate's library by line, and that cite has drifted. At HEAD the predicate is found by
  symbol: `build_commit` in `tools/unattended/lib-unattended.sh` (DERIVED, by grep). No criterion reads that cite.
  §4 Evidence's cite of spec 97's AC1 names 454dbf8d7, a fixed commit, and still holds there (DERIVED, by grep).
- The status header read DEFERRED at the pass's start, not INPROGRESS; the pass sets it CLOSED.
- The brief was already recorded for this unit by the `--brief` verb before the pass began (RUN.md's brief row for
  `TOOL-dWellOiledMachine-125`), so the pass did not record it a second time.

Owed to the main loop at the close: no arm is added or moved (spec §7). The gate legs §7 names run at the bar.
