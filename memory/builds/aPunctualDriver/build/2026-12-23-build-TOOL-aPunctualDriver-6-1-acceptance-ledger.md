# TOOL-aPunctualDriver-6 — acceptance ledger

**Serves:** log TOOL-aPunctualDriver-6
**Made-by:** owner
**Caused-by:** TOOL-aPunctualDriver-6
**Origin:** written

No merge bar, self-test suite or gate leg ran in the pass but the naming lexicon. Every observation is the builder's, on
2026-12-23, node a, over scratch repositories with a bare remote of their own.

**Evidences:** TOOL-aPunctualDriver-6
- AC1 — `unattended.sh --check-specs tRun` — over the four specs of a live run it exited 0. It named the second and the fourth as FORKED, the
  third and the fourth as DEFERRED, and printed no `none carries a refusal` line. Over the clean spec alone it printed the clean line and nothing else. With a
  THIN spec added it exited 1, printed that refusal, and still named the others.
- AC2 — `unattended.sh --dispatch tRun --pass ARCH-tRun-3 --writes work/x` — with no defer row, and then with one, it exited 1 with the check 49
  text. The run-state file's hash did not move, and the `xtrace` held no call of `init_spec_token_check`. The spec that is both kinds got the
  same refusal and no decision row. Set to INPROGRESS, the third spec was dispatched, and that trace does hold the call.
- AC3 — `grep -n "DEFERRED"` — each verbs guide names the line in its `--check-specs` entry and the refusal in its `--dispatch` entry, and
  `help/roles.md` names the line. `help/parallel-passes.md` names INPROGRESS in both places. `cmp` found the guide and its template the same.

**The arms, seen red.** Each block ran alone over a small fixture of its own, cut from the suite by its heading. All of their assertions
passed on this driver. Each break below was staged in a copy of the driver:

- the driver before this unit: the arm of `--check-specs` failed on the clean line and on both names, the dispatch arm declared the deferred
  unit, and the arm of the FORKED hold parked a row.
- the clean line kept beside a named spec: the assertion on what is named failed.
- a named spec that moves the exit: the assertion on the exit failed.
- the refusal moved below the FORKED hold: that hold answered first and parked a row, and both assertions failed.
- the refusal asked for the defer row: the dispatch after that row was spent was declared, and both assertions of that case failed. That
  case ran by itself, over a record holding a spent row, and passed on this driver.

**The ceiling, corrected by the main session.** `check-arms.py --report` reads 352 sites of 352 at this build's base and at each unit before
this one, and 353 at `90aac723de` (PINNED 2026-12-23). The spec's 351 was wrong, so its pass left the `harness arms` leg red.
The red fix `51dabc4041` puts the malformed build order of a unit and of a sibling behind one site, `check_order_verb`, and the leg reads 352.
A direct check drove `--dispatch` over two units in a scratch clone: a well-formed sibling got the order gate's answer, a malformed one and a
malformed own order each got check 49 with the file's name, and with the sibling's call cut that refusal was gone.

What this does not check: the suite's own run.
