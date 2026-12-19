# TOOL-dWellOiledMachine-126 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-126
**Caused-by:** TOOL-dWellOiledMachine-126

This pass ran no merge bar and no self-test suite, and no gate but the naming lexicon, which it did not need: it
named nothing new. The pass started from base `e26fe6cef`. It writes no product path and edits no other spec: by
S12 the rev bumps of specs 120 and 121 were the spec passes', and every spec this unit amends or reads (90, 94, 97,
108, 115, 120, 121) is CLOSED and stays frozen (P19). This pass observes AC1 to AC8 at HEAD on 2026-12-18 and
closes the spec. `<spec N>`, `<X of spec N>`, `<§K of spec N>` and `<unquoted>` are as the spec's §6 defines them;
a bullet is sliced from its label to the next column-0 `- **` label or heading and flattened with
`tr -s '\n ' ' '`. `$SCRATCH` was a directory under the session scratchpad. Every command below ran from the
repository root in Git Bash. `<walk>` is read from `<S10 of spec 108>`, as the first fold below records.

**Evidences:** TOOL-dWellOiledMachine-126
- AC1 — `<S1 of spec 120>` piped to `grep -c "97 S1's clause for 94 AC8"`, `<§1 of spec 120>` to
  `grep -c "population of the .git grep. line"`, `<§4 of spec 120>` to `grep -c "2 in 97 S1"` and
  `<AC1 of spec 120>` to `grep -cF "<S1 of spec 97>"` printed `1`, `1`, `1`, `1`; `<S1 of spec 97>` piped to
  `<unquoted>` printed `0` (PINNED 2026-12-18). Liveness: at `fe079c7c5^` the four spec 120 counts printed `0`,
  `0`, `0`, `0`, and `<S1 of spec 97>` at `454dbf8d7` piped to `<unquoted>` printed `2` (PINNED 2026-12-18).
- AC2 — `<S1 of spec 120>` piped to `grep -cF "<S10 of spec 108>"` and to
  `grep -c "Observed by AC4's clause on 108 S8 and S10"` printed `1` and `1`; `<AC4 of spec 115>` piped to
  `grep -cF "<S10 of spec 108>"` printed `1`; `git show 454dbf8d7:<spec 108>` sliced to S8 and piped to the
  quoted-pair grep printed `0` (PINNED 2026-12-18). Liveness: the `Observed by` count at `fe079c7c5^` and the
  115 AC4 count at `454dbf8d7` each printed `0` (PINNED 2026-12-18).
- AC3 — the consumes-from line of `<spec 115>` naming TOOL-dWellOiledMachine-108 and the hands-off line of
  `<spec 108>` naming TOOL-dWellOiledMachine-115, each piped to `grep -c "S8, S9, S10"`, printed `1` and `1`;
  `<§4 of spec 120>` piped to `grep -c "108's hands-off line to TOOL-dWellOiledMachine-115"` printed `1`
  (PINNED 2026-12-18). Liveness: both edge-line counts at `454dbf8d7` printed `0` (PINNED 2026-12-18).
- AC4 — `g=$(grep -o "python -c '[^']*'" <spec 120>)` cut one code span; `eval "$g $SCRATCH/staged.md"` over a
  scratch markdown file holding an `## 6. Acceptance criteria` heading and one bullet whose only code span is the
  supervisor's quoted path behind `--path=` exited 0 and printed one line, `<file> --path='tools/runtime/supervise.py'`;
  that file's §6 piped to `<unquoted>` printed `0`; `<AC2 of spec 120>` piped to `grep -cF "<graded>"` printed `1`;
  `<§5 of spec 120>` piped to `grep -c "approximates .check_path_shaped."` printed `1` (PINNED 2026-12-18).
  Liveness: the same `eval` over a second scratch file whose bullet holds the bare quoted path, with no `--path=`,
  printed `0` lines, and the two spec 120 counts at `454dbf8d7` printed `0` and `0` (PINNED 2026-12-18).
- AC5 — `<AC1 of spec 121>` and `<§4 of spec 121>` piped to `grep -c "exactly the line .subprocess calls"`
  printed `1` and `1`, and to `grep -cF 'grep -c "subprocess calls"'` printed `0` and `0`; `<S1 of spec 97>`
  piped to `grep -c "exactly the line .subprocess calls"` printed `1`, and `git show 454dbf8d7:<spec 97>` sliced
  to S1 the same way printed `0` (PINNED 2026-12-18). Liveness: the bare `subprocess calls` count at `454dbf8d7`
  printed `1` over `<AC1 of spec 121>` and `1` over `<§4 of spec 121>` (PINNED 2026-12-18).
- AC6 — `<AC11 of spec 121>` piped to `grep -cF '"63dbec5e8:tools/run-gates/held_halves.py"'`,
  `<S15 of spec 121>` to `grep -c "at 63dbec5e8"` and `<§4 of spec 115>` to
  `grep -c "held_halves.py. at 63dbec5e8"` printed `1`, `1`, `1`; after
  `git show "63dbec5e8:tools/run-gates/held_halves.py" > "$SCRATCH/held_halves.py"`, `eval "<walk>"` over it
  printed six lines ending `129`, `516`, `518`, `519`, `520`, `543`, then `subprocess calls 1`
  (PINNED 2026-12-18). Liveness: the three counts at `454dbf8d7` printed `0`, `0`, `0`; and the same walk over
  the live `tools/run-gates/held_halves.py`, last touched at `525d33285`, printed six other line numbers and
  `subprocess calls 2` (PINNED 2026-12-18), so a live read would have shifted, which is AC6's red case.
- AC7 — `<AC1 of spec 121>` piped to `grep -cF "<AC6 of spec 115>"` and `<AC10 of spec 121>` to
  `grep -cF "<AC8 of spec 115>"` and `grep -cF "<AC9 of spec 115>"` printed `1`, `1`, `1`; `<AC6 of spec 115>`
  piped to `grep -cF "awk '/^## 10"`, `<AC8 of spec 115>` to `grep -c "lib-unattended.sh@05ab0d1f8:1149"` and
  `<AC9 of spec 115>` to `grep -c "abb97.XXXXXX"` printed `1`, `1`, `1` (PINNED 2026-12-18). Liveness: the first
  two counts at `454dbf8d7` printed `0` and `0` (PINNED 2026-12-18).
- AC8 — `awk '/^## 9\./{p=1;next} /^## 10\./{p=0} p' <spec 120> | tr -s '\n ' ' '` piped to
  `grep -c "applies TOOL-dWellOiledMachine-126 (round-7 promotions audit"` and the same slice of `<spec 121>` to
  `grep -c "TOOL-dWellOiledMachine-126 (findings 3, 11, 15 and 16:"` printed `1` and `1` (PINNED 2026-12-18).
  Liveness: both at `fe079c7c5^` printed `0` (PINNED 2026-12-18).

All probes together, over HEAD and two earlier revisions, ran in under 7 s of wall time (PINNED 2026-12-18).

Found while probing, folded by M3 with no criterion's intent moved:
- `<walk>` reads empty. `<AC20 of spec 90>` still holds its `git grep` form: spec 90 is CLOSED and frozen, and 108
  S10 records the walk 90 AC20 runs in its own text. The walk cut from `<S10 of spec 108>` is byte-identical to the
  one cut from `<§4 of spec 115>` (DERIVED, string compare), so AC6 ran it from there, as unit 121's pass did.
- S12's route: the amendments entered specs 120 and 121 at `fe079c7c5` (`git log -S` over each revision-log
  phrase AC8 counts), whose subject reads "units 122 to 126", naming this unit by range, spells none of
  `TOOL-dWellOiledMachine-90` to `-94`, touches both specs, and carries `Pass: none` (PINNED 2026-12-18). It lands
  after unit 90's build `cd9a7e690` (`git merge-base --is-ancestor cd9a7e690 fe079c7c5` exits 0), so it did not
  precede the first code pass as S12 states; that is the ordering §8 F1 records and settles by AC8's rewrite.
- Files touched names specs 120 and 121 and the build README; both specs are CLOSED and frozen and were not
  written, and the README changes only by the build index render.
- §4 and §10 cite the spec-token checker and the ordering predicate's library by line, and those lines have
  drifted. At HEAD each is found by symbol: `check_path_shaped`, `extract_acceptance` and `TICK` in
  `tools/check-spec-tokens.py`, and `build_commit` in `tools/unattended/lib-unattended.sh` (DERIVED, by grep).
  No criterion reads the line cites; `<graded>` loads the checker by module and calls the three by name.
- §4 Evidence names `dc732dba3` as `tools/run-gates/held_halves.py`'s last commit; at HEAD it is `525d33285`
  (DERIVED, by `git log -1`). At `63dbec5e8` the file's last commit is still `dc732dba3` (DERIVED), and AC6 reads
  the file there, so no criterion reads the stale name.
- The status header read DEFERRED at the pass's start, not INPROGRESS; the pass sets it CLOSED.
- The brief was already recorded for this unit by the `--brief` verb before the pass began (RUN.md's brief row for
  `TOOL-dWellOiledMachine-126`), so the pass did not record it a second time.

Owed to the main loop at the close: no arm is added or moved (spec §7). The gate legs §7 names run at the bar.
