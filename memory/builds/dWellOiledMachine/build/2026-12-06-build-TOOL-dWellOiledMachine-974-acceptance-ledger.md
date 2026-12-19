# TOOL-dWellOiledMachine-974 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-974
**Caused-by:** TOOL-dWellOiledMachine-974

No merge bar and no self-test suite ran in this pass, and no gate leg but the naming lexicon. The criteria
were observed on 2026-12-06 at base `a57431fa9` with this pass's change applied, from the worktree root,
after `python tools/policy/policy.py lists --derive unpurposed-namespaces` wrote the derived file to the
session scratchpad (45 rows, PINNED 2026-12-06). The plants in AC2 were made in the worktree's own
`memory/project/unpurposed-namespaces.txt` and restored by `git checkout --`; `git status --porcelain
memory/project` printed nothing after. The section 7 `New arm:` line was written, not run: the
`lists-population` case's RED-first observation, and the legs section 7 lists, are owed to the main
loop at the close.

**Evidences:** TOOL-dWellOiledMachine-974
- AC1 — `lists --check unpurposed-namespaces --derived <file>` exit 0, last line
  `policy lists: green · 0 finding(s)`; `lists --write` with the same file printed
  `policy lists: wrote memory/project/unpurposed-namespaces.txt · drained 0: none`, exit 0;
  `git diff --exit-code` on the home exit 0.
- AC2 — the planted home row and the copy's row: `lists --check` exit 1 naming
  `zz-planted: added to a shrink-only list above the base`; the copy alone, home restored: exit 1 naming
  `zz-planted: derived, and the list lacks it: a shrink-only list gains no name`; the planted home with
  the plain derived file under `--write`: `drained 1: zz-planted`, exit 0, and the home byte-identical
  to `HEAD` (`git diff --exit-code` exit 0).
- AC3 — `no-such-population`: exit 2, stderr
  `policy: refused · no-such-population:0 · no [[ledger]] registration names no-such-population, so the list has no home`;
  `--write legacy-homes`: exit 2 naming `legacy-homes` and its two fields; `--write landed-steps`: exit 2
  naming `landed-steps` and its direction `append-only`; `git status --porcelain memory/project` empty;
  the row `zz-planted<TAB>x`: exit 2, `the count is not a positive integer`. A missing derived file also
  exits 2 naming it, and a working directory in no repository exits 2.
- AC4 — `lists --check unpurposed-namespaces` exit 2 printing the usage line carrying
  `lists --check|--write <population> --derived <file>`; `help/policy.md` carries `--derived <file>`;
  `lists --derive unpurposed-namespaces` exit 0. The present form `lists --check` still exits 0 green over
  its four lists.
