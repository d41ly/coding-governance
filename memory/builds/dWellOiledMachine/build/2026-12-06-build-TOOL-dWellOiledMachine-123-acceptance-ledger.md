# TOOL-dWellOiledMachine-123 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-123
**Caused-by:** TOOL-dWellOiledMachine-123

This pass ran no merge bar and no self-test suite, and no gate but the naming lexicon, which it did not need: it
named nothing new. The pass started from base `d50768869`. It writes no product path and edits no other spec: by S3
the rev bump of spec 121 was the spec passes', and specs 115 and 121 are CLOSED and stay frozen (P19). This pass
observes AC1 to AC3 at HEAD on 2026-12-18 and closes the spec. `<spec N>`, `<X of spec N>` and `<§K of spec N>` are
as the spec's §6 defines them; a bullet is sliced from its label to the next column-0 `- **` label or heading and
flattened with `tr -s '\n ' ' '`. Every command below ran from the repository root in Git Bash.

**Evidences:** TOOL-dWellOiledMachine-123
- AC1 — `<AC4 of spec 121>` piped to `grep -cF "<S12 of spec 115>"` printed `1`, to `grep -cF "<AC6 of spec 115>"`
  printed `1`, and to `grep -c "absence check S5 writes into spec 115 was deleted"` printed `1` (PINNED 2026-12-18).
  Liveness: over `git show fe079c7c5^:<spec 121>` the same three greps printed `0`, `0` and `0` (PINNED 2026-12-18),
  so the criterion reads red on the AC4 that carried no presence count and no deletion red case.
- AC2 — `<S12 of spec 115>` piped to `grep -c "requires .not in ok. absent"` printed `1`, and `<AC6 of spec 115>`
  and `<§4 of spec 115>` each piped to `grep -cF 'grep -c "not in ok"'` printed `1` and `1`; with
  `<S12 of spec 115>` first piped through `sed 's/requires .not in ok. absent//'` the same count printed `0`
  (PINNED 2026-12-18). Liveness: over `git show fe079c7c5^:<spec 115>`, before 121 S5 landed, the three presence
  counts printed `0`, `0` and `0` (PINNED 2026-12-18), so a missing absence check reads red, and the staged deletion
  reads red at HEAD.
- AC3 — `awk '/^## 9\./{p=1;next} /^## 10\./{p=0} p' <spec 121> | tr -s '\n ' ' ' | grep -c "TOOL-dWellOiledMachine-123 (finding 9:"`
  printed `1` (PINNED 2026-12-18): spec 121's revision log records this unit's amendment; at `fe079c7c5^` it printed
  `0` (PINNED 2026-12-18).

All probes together, over HEAD and two earlier revisions, ran in 2 s of wall time (PINNED 2026-12-18).

Found while probing, folded by M3 with no criterion's intent moved:
- S3's route: the amendment entered spec 121 at `fe079c7c5` (`git log -S "TOOL-dWellOiledMachine-123 (finding 9:"`
  over spec 121), whose subject reads "units 122 to 126", naming this unit by range, spells none of
  `TOOL-dWellOiledMachine-90` to `-94`, touches spec 121, and carries `Pass: none` (PINNED 2026-12-18). It lands after
  unit 90's build `cd9a7e690` (`git merge-base --is-ancestor fe079c7c5 cd9a7e690` exits 1), so it did not precede the
  first code pass as S3 states; that is the ordering §8 F1 records and settles by AC3's rewrite.
- Files touched names spec 121 and the build README; spec 121 is CLOSED and frozen and was not written, and the
  README changes only by the build index render.
- §4's Evidence cites spec 121 by line and §10 cites the ordering predicate's library by line; both have drifted. At
  HEAD the predicate is found by symbol: `build_commit` in `tools/unattended/lib-unattended.sh` (DERIVED, by grep).
  No criterion reads either line cite.
- The status header read DEFERRED at the pass's start, not INPROGRESS; the pass sets it CLOSED.
- The brief was already recorded for this unit by the `--brief` verb before the pass began (RUN.md's brief row for
  `TOOL-dWellOiledMachine-123`), so the pass did not record it a second time.

Owed to the main loop at the close: no arm is added or moved (spec §7). The gate legs §7 names run at the bar.
