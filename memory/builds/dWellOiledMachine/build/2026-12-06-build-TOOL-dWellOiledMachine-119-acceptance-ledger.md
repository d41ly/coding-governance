# TOOL-dWellOiledMachine-119 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-119
**Caused-by:** TOOL-dWellOiledMachine-119

This pass ran no merge bar and no self-test suite, and no gate but the naming lexicon, which it did not need: it
named nothing new. The pass started from base `1c8494f59`. It writes no product path and edits no other spec: by S3
the rev bump of spec 115 was the spec passes', and spec 115 is CLOSED and stays frozen (P19). This pass observes AC1
to AC3 at HEAD on 2026-12-18 and closes the spec. `<spec N>` and `<X of spec N>` are as the spec's §6 defines them:
the bullet sliced from its label to the next column-0 `- **` label or heading, flattened with `tr -s '\n ' ' '`.
Every command below ran from the repository root in Git Bash.

**Evidences:** TOOL-dWellOiledMachine-119
- AC1 — `<AC6 of spec 115>` piped to `grep -c "'tools/runtime/supervise.py' 'tools/memory-tree/door_fixture.py'"`
  printed `1`, to `grep -c "FileNotFoundError"` printed `1`, and to `grep -c "over .supervise.py. and"` printed `0`
  (PINNED 2026-12-18). Liveness: over `git show 63dbec5e8:<spec 115>` the three counts printed `0`, `0` and `1`
  (PINNED 2026-12-18), so the criterion reads red where AC6 still runs the walk over the bare names.
- AC2 — folded by M3, see below: the walk was cut from `<S1 of spec 97>`, which supersedes 90 AC20, with the
  criterion's own `grep -o 'python -c "[^"]*"'`, which found exactly one span (PINNED 2026-12-18). `git ls-files
  --error-unmatch 'tools/runtime/supervise.py' 'tools/memory-tree/door_fixture.py'` exited `0`; `eval "$w
  'tools/runtime/supervise.py' 'tools/memory-tree/door_fixture.py'"` printed the one line `subprocess calls 36`, which
  `tail -1` shows and which matches `^subprocess calls [1-9]`; and `eval "$w supervise.py"` exited `1`, its last line
  `FileNotFoundError: [Errno 2] No such file or directory: 'supervise.py'` (PINNED 2026-12-18). The bare-name run is
  the negative: a bare name does not resolve from the root.
- AC3 — `awk '/^## 9\./{p=1;next} /^## 10\./{p=0} p' <spec 115> | tr -s '\n ' ' ' | grep -c "TOOL-dWellOiledMachine-119 (finding 21:"`
  printed `1` (PINNED 2026-12-18): spec 115's revision log records this unit's amendment; at `63dbec5e8` it printed
  `0` (PINNED 2026-12-18).

Each probe above ran in 1 s of wall time or less (PINNED 2026-12-18).

Found while probing, folded by M3 with no criterion's intent moved:
- AC2 cannot hold as written: `<AC20 of spec 90>` at HEAD is the frozen `git grep` line and carries no `python -c "`
  span, so `w` is empty (its length printed `0`, PINNED 2026-12-18) and the criterion's `eval` would run the first
  path as a command. Spec 90 is CLOSED and frozen (P19); spec 97 S1 records the walk as a supersession of 90 AC20
  ("The walk is spelled in this item alone among the specs"), and spec 115's AC6 now names "97 S1's walk" since the
  wave 5c pass `b61fcc264`. The walk was therefore cut from `<S1 of spec 97>`, the one place it is spelled, which is
  what AC2's "takes it from there" (§4, How AC2 runs the walk) means once 90 AC20 is superseded. Not run: the literal
  `eval` over an empty `w`.
- Spec 115's sixth criterion opens "When 97 S1's walk runs, as 97 S1 spells it", not S1's "90 AC20's walk", for the same
  supersession; the quoted pair and the red case S1 and S2 name are present, which is what AC1 reads.
- S3's route: the amendment entered spec 115 at `26dbb147a` (`git log -S "TOOL-dWellOiledMachine-119 (finding 21:"`
  over spec 115), whose subject reads "units 116 to 121", naming this unit by range, spells none of
  `TOOL-dWellOiledMachine-90` to `-94`, touches spec 115, and carries `Pass: none` (PINNED 2026-12-18). It lands
  after unit 90's build `cd9a7e690` (`git merge-base --is-ancestor 26dbb147a cd9a7e690` exits 1), so it did not
  precede the first code pass as S3 states; that is the ordering §8 F1 records and settles by AC3's rewrite.
- Files touched names spec 115 and the build README; spec 115 is CLOSED and frozen and was not written, and the
  README changes only by the build index render.
- §10 cites `build_commit` in `tools/unattended/lib-unattended.sh` by line, and that line has drifted; at HEAD it is
  found by `grep -n "^build_commit()" tools/unattended/lib-unattended.sh` (DERIVED). No criterion reads it.
- The status header read DEFERRED at the pass's start, not INPROGRESS; the pass sets it CLOSED.
- The brief was already recorded for this unit by the `--brief` verb before the pass began (RUN.md's brief row for
  `TOOL-dWellOiledMachine-119`), so the pass did not record it a second time.

Owed to the main loop at the close: no arm is added or moved (spec §7). The gate legs §7 names run at the bar.
