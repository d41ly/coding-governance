# TOOL-dWellOiledMachine-121 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-121
**Caused-by:** TOOL-dWellOiledMachine-121

This pass ran no merge bar and no self-test suite, and no gate but the naming lexicon, which it did not need: it
named nothing new. The pass started from base `2b0e193c8`. It writes no product path and edits no other spec: by
S18 the rev bumps of specs 110, 113, 114 and 115 were the spec passes', and every spec this unit amends or reads
(90, 94, 97, 98, 101, 103, 104, 106 to 108, 110, 113 to 115) is CLOSED and stays frozen (P19); spec 92 is WONTDO.
This pass observes AC1 to AC14 at HEAD on 2026-12-18 and closes the spec. `<spec N>`, `<X of spec N>` and `<§K of
spec N>` are as the spec's §6 defines them; a bullet is sliced from its label to the next column-0 `- **` label or
heading and flattened with `tr -s '\n ' ' '`. Every command below ran from the repository root in Git Bash.
`<walk>` is read from `<S10 of spec 108>`, as the first fold below records.

**Evidences:** TOOL-dWellOiledMachine-121
- AC1 — `<AC8 of spec 94>`, `<S1 of spec 97>` and `<AC1 of spec 97>` piped to
  `grep -cE "prints nothing|expecting no output"` printed `0`, `0`, `0` and to
  `grep -c "exactly the line .subprocess calls"` printed `1`, `1`, `1`; `<S11 of spec 115>` piped to
  `grep -c "expecting exactly the line"` and to `grep -c "it prints exactly the line"` printed `1` and `1`;
  `<AC6 of spec 115>` piped to `grep -c "expecting no output"` printed `1`; `<AC1 of spec 97>` piped to
  `grep -c "door fixture, .supervise.py."` printed `0` and its quoted-pair `grep -o | grep -c .` printed `2`
  (PINNED 2026-12-18). Liveness: `<AC1 of spec 97>` at `454dbf8d7` piped to the no-output grep printed `1`.
- AC2 — `<AC15 of spec 108>` piped to `grep -c 'grep -c "tree-wide re-render"'` printed `1`; `<§4 of spec 115>`
  piped to `grep -c "a key on the unit id reads 1"` printed `1`; `<S1 of spec 90>` piped to
  `grep -c "tree-wide re-render"` printed `0` (PINNED 2026-12-18), folded by M3, see below.
- AC3 — `<AC7 of spec 115>` piped to `grep -c "copy of .'tools/runtime/"` printed `1`; `<AC10 of spec 108>` piped
  to the quoted-pair grep and to `grep -c "copy of .'tools/runtime/"` printed `1` and `1` (PINNED 2026-12-18).
- AC4 — `eval "<walk>" <f>` over three scratch Python files: the inline `resolve_shell_argv(["bash", "x"])` spawn
  printed `<f> 2` then `subprocess calls 1`; the variable-held `argv = ["bash", "x.sh"]` form printed `<f> 2` then
  `subprocess calls 1`; the `[resolve_bash(s), s]` spawn printed only `subprocess calls 1`. `grep -c "not in ok"`
  over `<spec 90>` printed `0`; `<§4 of spec 115>` cut to its walk printed `0` for `not in ok` and `1` for
  `subprocess calls`; the pinned `resolve_shell_argv` cite count over `<spec 115>` printed `1`; `<S12 of spec 115>`
  piped to `grep -c "requires .not in ok. absent"`, and `<AC6 of spec 115>` and `<§4 of spec 115>` each piped to
  `grep -cF 'grep -c "not in ok"'`, printed `1`, `1`, `1`; and the `git show 454dbf8d7:<spec 115>` walk count of
  `not in ok` printed `1` (PINNED 2026-12-18). Liveness: the walk at `454dbf8d7` over the inline resolver file
  printed only `subprocess calls 1`, so the old walk passes the spawn the new one flags.
- AC5 — `<S10 of spec 108>` and `<AC8 of spec 94>` each piped to `grep -cF "cmd = ['bash'"`,
  `grep -cF "args=['bash'"` and `grep -cF "] + y"` printed `1` six times; `<AC7 of spec 115>` piped to
  `grep -cF "args=['bash'"` printed `1` (PINNED 2026-12-18).
- AC6 — the `fold -s -w 60 <spec 108>` §4 count of `0 for each full path and 1 for each bare name` printed `1`;
  spec 115's §6 preamble count of the flattened `<§K of spec N>` form printed `1`; `<S2 of spec 110>` piped to
  `grep -c "<spec 97> | tr -s"` printed `1` (PINNED 2026-12-18).
- AC7 — `<AC1 of spec 103>` piped to `grep -c "p'\" <spec 96>"` and `<AC1 of spec 106>` to
  `grep -c "p'\" <spec 97>"` printed `0` and `0`; `<AC1 of spec 113>` and `<AC1 of spec 114>` piped to
  `grep -c "it prints 0"` printed `1` and `1` (PINNED 2026-12-18). Liveness: at `63dbec5e8` the 103 count printed
  `1` and the 113 count `0`.
- AC8 — `<AC3 of spec 115>` and `<AC14 of spec 115>` piped to `grep -c "Fixture of spec"` printed `1` and `1`;
  all three of AC3, AC9 and AC14 piped to the open `sed -n '/^### Fixture/,/^### /p'` grep printed `0`;
  `<AC9 of spec 115>` piped to `grep -c "Fixture of spec"` printed `0` (PINNED 2026-12-18), folded by M3, see
  below. The scratch markdown fixture, `### Fixture` after `### Alternatives rejected` with the loader string once
  in §4 and once in §6, counted the loader `1` through the bounded awk range and `2` through the open `sed -n`
  range (PINNED 2026-12-18).
- AC9 — `<AC16 of spec 115>` piped to `grep -cF "Files touched/{p=1;next}"` printed `1` and to
  `grep -c 'grep -c "tools/memory-tree/README.md"'` printed `0`; `<AC11 of spec 108>` piped to
  `grep -cF "Files touched/{p=1;next}"` printed `1` (PINNED 2026-12-18).
- AC10 — `abb95.XXXXXX` over `<spec 101>`, `abb96.XXXXXX` over `<spec 104>` and `abb97.XXXXXX` over `<spec 107>`
  counted `3`, `3`, `3`; `never share a repository` counted `1` in each; the pinned `lib-unattended.sh` cite over
  `<spec 98>` counted `1`; `awk '/^## 10\./{p=1} p' <spec 108> | grep -c test_no_bare_bash_argv` printed `2`;
  `<AC8 of spec 115>`, `<AC9 of spec 115>` and `<AC6 of spec 115>` piped to their three counts printed `1`, `1`,
  `1` (PINNED 2026-12-18).
- AC11 — `<§4 of spec 115>` and `<§4 of spec 108>` piped to `grep -c "129, 516, 518, 519, 520 and 543"` printed
  `1` and `1`, and `<§4 of spec 115>` piped to `grep -c "held_halves.py. at 63dbec5e8"` printed `1`; after
  `git show "63dbec5e8:tools/run-gates/held_halves.py"` was written to the run's scratch directory, `eval "<walk>"`
  over it printed lines `129`, `516`, `518`, `519`, `520`, `543` and `subprocess calls 1` (PINNED 2026-12-18).
- AC12 — `<§10 of spec 115>` piped to `grep -c "leaves unchanged"` printed `1` and to `grep -c "widened from"`
  printed `0`; `<S11 of spec 115>` piped to `grep -c "modelled on"` printed `1` and to `grep -c "this walk widens"`
  printed `0` (PINNED 2026-12-18).
- AC13 — `<S2 of spec 110>` piped to `grep -cF "tr '\n' ' '"` printed `1` and to `grep -c 'grep -c "AC20"'`
  printed `0`; `<§4 of spec 110>` piped to `grep -c "108 S10 also names"` printed `1`; `<AC22 of spec 108>` piped to
  `grep -cF "tr '\n' ' '"` printed `1` (PINNED 2026-12-18).
- AC14 — spec 115's flattened revision log piped to `grep -c "TOOL-dWellOiledMachine-121 (findings 2, 3, 4, 6,"`
  printed `1`, spec 113's piped to `grep -c "applies TOOL-dWellOiledMachine-121 S9 (round-6"` printed `1`, and the
  WONTDO status count over `<spec 92>` printed `1` (PINNED 2026-12-18). Liveness: spec 115's count at `63dbec5e8`
  printed `0`.

All probes together ran in under 5 s of wall time (PINNED 2026-12-18).

Found while probing, folded by M3 with no criterion's intent moved:
- `<walk>` reads empty. `<AC20 of spec 90>` still holds its `git grep` form: spec 90 is CLOSED and frozen, and 108
  S10 records the walk 90 AC20 runs in its own text. The walk cut from `<S10 of spec 108>` is byte-identical to the
  one cut from `<§4 of spec 115>` (DERIVED, string compare), so AC4 and AC11 ran it from there.
- AC2's clause on `<S1 of spec 90>` cannot hold: spec 95 is CLOSED at d2c7b8609 and spec 90 is CLOSED, so 108 S17
  records the sentence 95 S1 would have added to 90's S1 rather than writing it there, and 108 AC15 reads
  `<S17 of spec 108>` in place of 90's S1. `<S17 of spec 108>` piped to
  `grep -c "refreshed by TOOL-dWellOiledMachine-93's tree-wide re-render"` printed `1`, and 90's S1 at `63dbec5e8`
  printed `0` too (PINNED 2026-12-18): the pointer is spelled and AC15 keys on a phrase 95 S1 does not carry,
  which is AC2's intent.
- AC8's `Fixture of spec` clause cannot hold for 115 AC9: this spec's rev-5 pointed AC9's range at spec 101's
  `### The fixture` sub-head, which `<Fixture of spec N>`'s `^### Fixture` key does not match, so AC9 spells the
  bounded awk range inline, ending at the next sub-head or numbered section. Its open `sed -n` count reads `0`, so
  no fixture range of spec 115 runs to the end of the file, which is AC8's intent.
- S18's route: the amendments entered specs 110, 113, 114 and 115 at `26dbb147a`, whose subject names this unit
  by range ("units 116 to 121") and none of `TOOL-dWellOiledMachine-90` to `-94`; it lands after unit 90's build
  `cd9a7e690` (`git merge-base --is-ancestor 26dbb147a cd9a7e690` exits 1), the ordering §8 F1 records and settles.
- Files touched names specs 110, 113, 114 and 115 and the build README; the four specs are CLOSED and frozen and
  were not written, and the README changes only by the build index render.
- §3, §4 and §10 cite code by line, and those lines have drifted or moved. At HEAD each is found by symbol:
  `test_no_bare_bash_argv` in `tools/run-gates/measure_legs.py`, `resolve_shell_argv` defined in
  `tools/govkit/upgrade_steps.py` and re-exported by `tools/govkit/govkit.py`, the `resolve_bash_py` block in
  `tools/lib/resolve_bash.py`, and `build_commit` in `tools/unattended/lib-unattended.sh` (DERIVED, by grep). No
  criterion reads the line cites.
- The status header read DEFERRED at the pass's start, not INPROGRESS; the pass sets it CLOSED.
- The brief was already recorded for this unit by the `--brief` verb before the pass began (RUN.md's brief row for
  `TOOL-dWellOiledMachine-121`), so the pass did not record it a second time.

Owed to the main loop at the close: no arm is added or moved (spec §7). The gate legs §7 names run at the bar.
