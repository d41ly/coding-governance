# TOOL-dWellOiledMachine-120 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-120
**Caused-by:** TOOL-dWellOiledMachine-120

This pass ran no merge bar and no self-test suite, and no gate but the naming lexicon, which it did not need: it
named nothing new. The pass started from base `444c08542`. It writes no product path and edits no other spec: by S4
the rev bump of spec 115 was the spec passes', and specs 90, 94, 97, 108 and 115 are CLOSED and stay frozen (P19).
This pass observes AC1 to AC3 at HEAD on 2026-12-18 and closes the spec. `<spec N>`, `<X of spec N>`, `<§K of spec
N>`, `<unquoted>` and `<graded>` are as the spec's §6 defines them; a bullet is sliced from its label to the next
column-0 `- **` label or heading and flattened with `tr -s '\n ' ' '`. Every command below ran from the repository
root in Git Bash.

**Evidences:** TOOL-dWellOiledMachine-120
- AC1 — `<S6 of spec 115>` piped to `grep -c "'tools/runtime/supervise.py' 'tools/memory-tree/door_fixture.py'"`
  printed `1` and to `<unquoted>` printed `0`, while `git show 63dbec5e8:<spec 115>` sliced to S6 and piped to
  `<unquoted>` printed `2`; `<§5 of spec 115>` piped to `grep -c "refuses every unit while it does"` printed `1` and
  `<§7 of spec 115>` piped to `grep -c "are words it skips"` printed `1`; `<S8 of spec 108>` piped to `<unquoted>`
  printed `0`; `<S1 of spec 97>` piped to `<unquoted>` printed `0`, while `git show 454dbf8d7:<spec 97>` sliced to
  S1 printed `2`; `<AC4 of spec 115>` piped to `grep -cF "<S10 of spec 108>"` printed `1`; and the consumes-from line
  of `<spec 115>` naming TOOL-dWellOiledMachine-108 and the hands-off line of `<spec 108>` naming
  TOOL-dWellOiledMachine-115, each piped to `grep -c "S8, S9, S10"`, printed `1` and `1` (PINNED 2026-12-18).
  Liveness: over `git show 63dbec5e8:<spec 115>` the S6 quoted grep, the §5 grep, the §7 grep and the AC4 grep each
  printed `0` (PINNED 2026-12-18), so the criterion reads red where the round-7 audit found the text.
- AC2 — `awk '/^## 6\./{p=1;next} /^## 7\./{p=0} p'` over specs 90, 97, 108 and 115, each piped to `<unquoted>`,
  printed `0`; over spec 94 it printed `3` (PINNED 2026-12-18), folded by M3, see below. `<AC8 of spec 108>` and
  `<AC1 of spec 97>` piped to `grep -c "'tools/runtime/supervise.py' 'tools/memory-tree/door_fixture.py'"` each
  printed `1`. `<graded>` over the five specs piped to `grep -c "supervise.py\|door_fixture.py"` printed `3`
  (PINNED 2026-12-18), the same three words of spec 94; the same predicate over the tree at HEAD and at `b61fcc264^`
  in place of `0689e7fa` counted `0` fixture words in each (PINNED 2026-12-18). The scratch fixture, one markdown
  file holding `## 6. Acceptance criteria` and one bullet whose only code span is the supervisor's quoted path
  behind `--path=`, made `<graded>` print one line, `<fixture> --path='tools/runtime/supervise.py'`, while its §6
  piped to `<unquoted>` printed `0` (PINNED 2026-12-18): `<graded>` catches the form `<unquoted>` misses.
- AC3 — `awk '/^## 9\./{p=1;next} /^## 10\./{p=0} p' <spec 115> | tr -s '\n ' ' ' | grep -c "TOOL-dWellOiledMachine-120 (finding 17:"`
  printed `1` (PINNED 2026-12-18): spec 115's revision log records this unit's amendment; at `63dbec5e8` it printed
  `0` (PINNED 2026-12-18).

All probes together ran in 3 s of wall time (PINNED 2026-12-18).

Found while probing, folded by M3 with no criterion's intent moved:
- AC2 cannot hold as written on spec 94. Its three unquoted words are spec 94's own criteria AC4 and AC7, which run
  `tools/runtime/supervise.py` and `tools/memory-tree/door_fixture.py`, files spec 94's Files touched names. They
  entered spec 94 at the wave 5c pass `b61fcc264` (`git log -S` over spec 94), not at the cross-read, and over
  `63dbec5e8:<spec 94>` the §6 count printed `0` (PINNED 2026-12-18). Both files were tracked before that pass:
  `git ls-tree -r b61fcc264^` lists both, added by `017648cd3` (door_fixture.py, unit 58) and `12cf8f00e`
  (supervise.py, unit 6) on 2026-12-08 (DERIVED, `git log --diff-filter=A`). So the spec's premise that the
  amendments meet a tree without the two files, the `0689e7fa` tree `<graded>` grades against, does not hold for
  these writes, and the `spec tokens` paths join, which grades against `git ls-files`, reads them resolved:
  `git ls-files --error-unmatch 'tools/runtime/supervise.py' 'tools/memory-tree/door_fixture.py'` exits `0`, and
  `<graded>` over the HEAD tree counts `0` fixture words. AC2's intent, that no write leaves `--dispatch` refused by
  an untracked fixture path, is observed; its literal count over spec 94 reads `3`. Spec 94 is CLOSED and frozen,
  so the words stay.
- §1 and §4 say units 90 and 94 build the two files; the history says units 6 and 58 did (above). No criterion
  reads which unit built them.
- S4's route: the amendment entered spec 115 at `26dbb147a` (`git log -S "TOOL-dWellOiledMachine-120 (finding
  17:"` over spec 115), whose subject reads "units 116 to 121", naming this unit by range, spells none of
  `TOOL-dWellOiledMachine-90` to `-94`, touches spec 115, and carries `Pass: none` (PINNED 2026-12-18). It lands
  after unit 90's build `cd9a7e690` (`git merge-base --is-ancestor 26dbb147a cd9a7e690` exits 1), so it did not
  precede the first code pass as S4 states; that is the ordering §8 F1 records and settles by AC3's rewrite.
- Files touched names spec 115 and the build README; spec 115 is CLOSED and frozen and was not written, and the
  README changes only by the build index render.
- §4 and §10 cite the checker, the design library, the unattended conf, the unattended driver and its library by
  line, and those lines have drifted. At HEAD each is found by symbol: `NOT_A_TOKEN` in
  `tools/memory-tree/design_lib.py`, `check_path_shaped` and `scan_live_spec` in `tools/check-spec-tokens.py`,
  `SPEC_TOKENS_CLI` in `.unattended.conf`, and `build_commit` in `tools/unattended/lib-unattended.sh` (DERIVED, by
  grep). §4's probe still holds: `check_path_shaped` printed `False` for the quoted supervisor path and `True` for
  the bare one (PINNED 2026-12-18). No criterion reads the line cites.
- The status header read DEFERRED at the pass's start, not INPROGRESS; the pass sets it CLOSED.
- The brief was already recorded for this unit by the `--brief` verb before the pass began (RUN.md's brief row for
  `TOOL-dWellOiledMachine-120`), so the pass did not record it a second time.

Owed to the main loop at the close: no arm is added or moved (spec §7). The gate legs §7 names run at the bar.
