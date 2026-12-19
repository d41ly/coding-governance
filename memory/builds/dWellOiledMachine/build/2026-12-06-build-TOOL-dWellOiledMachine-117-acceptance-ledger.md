# TOOL-dWellOiledMachine-117 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-117
**Caused-by:** TOOL-dWellOiledMachine-117

This pass ran no merge bar and no self-test suite, and no gate but the naming lexicon, which it did not need: it
named nothing new. The pass started from base `17c8753ce`. It writes no product path and edits no other spec: by S3
the rev bump of spec 115 was the spec passes', and spec 115 is CLOSED and stays frozen (P19). This pass observes AC1
to AC3 at HEAD on 2026-12-18 and closes the spec. `<spec N>` and `<X of spec N>` are as the spec's §6 defines them:
the bullet sliced from its label to the next column-0 `- **` label or heading, flattened with `tr -s '\n ' ' '`.
Every command below ran from the repository root in Git Bash.

**Evidences:** TOOL-dWellOiledMachine-117
- AC1 — `<AC4 of spec 115>` piped to
  `grep -c "error-unmatch 'tools/runtime/supervise.py' 'tools/memory-tree/door_fixture.py'"` printed `1` and to
  `grep -c "git ls-files --error-unmatch supervise.py"` printed `0`; §4 of spec 115, sliced by the criterion's `awk`
  and flattened, piped to `grep -c "neither file sits at the root"` printed `1` (PINNED 2026-12-18). Liveness: over
  `git show 63dbec5e8:<spec 115>` the same three counts printed `0`, `1` and `0` (PINNED 2026-12-18), so the
  criterion reads a negative where the bare-name clause stands and the grounding line is absent.
- AC2 — `git ls-files --error-unmatch 'tools/runtime/supervise.py' 'tools/memory-tree/door_fixture.py'` listed both
  paths and exited `0`, and `git ls-files --error-unmatch supervise.py door_fixture.py` printed "did not match any
  file(s) known to git" for both and exited `1` (PINNED 2026-12-18). Units 90 and 94 have built both files.
- AC3 — `awk '/^## 9\./{p=1;next} /^## 10\./{p=0} p' <spec 115> | tr -s '\n ' ' ' | grep -c "TOOL-dWellOiledMachine-117 (finding 9:"`
  printed `1` (PINNED 2026-12-18): spec 115's revision log records this unit's amendment; at `63dbec5e8` it printed
  `0`.

Each probe above ran in 1 s of wall time or less (PINNED 2026-12-18).

Found while probing, folded by M3 with no criterion moved:
- S3's route: the amendment entered spec 115 at `26dbb147a` (`git log -S "TOOL-dWellOiledMachine-117 (finding 9:"`
  over spec 115), whose subject reads "units 116 to 121", naming this unit by range, spells none of
  `TOOL-dWellOiledMachine-90` to `-94`, touches spec 115, and carries `Pass: none` (PINNED 2026-12-18). It lands
  after unit 90's build `cd9a7e690` (`git merge-base --is-ancestor 26dbb147a cd9a7e690` exits 1), so it did not
  precede the first code pass as S3 states; that is the ordering §8 F1 records and settles by AC3's rewrite.
- Files touched names spec 115 and the build README; spec 115 is CLOSED and frozen and was not written, and the
  README changes only by the build index render.
- §4 and §10 cite `NOT_A_TOKEN` in `tools/memory-tree/design_lib.py` and `build_commit` in
  `tools/unattended/lib-unattended.sh` by line, and both lines have drifted; at HEAD they are found by
  `grep -n "^NOT_A_TOKEN" tools/memory-tree/design_lib.py` and `grep -n "^build_commit()" tools/unattended/lib-unattended.sh`
  (DERIVED). No criterion reads either line.
- The status header read DEFERRED at the pass's start, not INPROGRESS; the pass sets it CLOSED.

Owed to the main loop at the close: no arm is added or moved (spec §7). The gate legs §7 names run at the bar.
