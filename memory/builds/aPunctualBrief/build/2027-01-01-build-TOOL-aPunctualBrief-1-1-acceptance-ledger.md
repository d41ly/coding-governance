**Serves:** log TOOL-aPunctualBrief-1
**Caused-by:** TOOL-aPunctualBrief-1

# Acceptance ledger — one reader of a brief row, and the commit check that asks it

Node `a`, 2027-01-01, over the unit's own pass, before its commit, at the spec's rev-1. The builder made each observation. No suite and no
merge bar ran.

**Evidences:** TOOL-aPunctualBrief-1

- AC1 — `python tools/unattended/brief_row.py --fixture` — exit 0, one `ok` line a case, then `43 case(s) · 0 failed`. In a scratch copy of the
  kit, `GIT_INDEX_FILE` dropped from the index read fails both pathspec cases and the unreadable index, and the first row taken for the last
  fails the re-brief, the moved last row and the shell reader's case. Six more breaks each failed a case: the replace pin, the phase, the index
  question, `left-out`, the whole id and the cutoff's own day.
- AC2 — `python tools/unattended/brief_row.py at <slug> <unit> --tree <commit>` — `TOOL-aNamedLanding-3` at `4af8cafad6` exits 1 with `no-row`,
  `TOOL-aForeignRunner-3` at `c5a99c19f7` exits 0 with `usable`, and `TOOL-dWitnessedBar-2` at `c19b841698` exits 0 with
  `not-owed` and `its run reads LANDED`.
- AC3 — `bash <scratch>/cc.sh <tree> <scratch>`, `<tree>` the absolute path of this tree, since `.` copies no kit into the clone — `never · exit 1` with `no-row` and the `--brief` command; `left-out · exit 1` with
  `stage the run record by name`; `staged · exit 0`.
- AC4 — `git grep -c 'fail 49 "' -- tools/unattended/unattended.sh` — 46, and 46 at `e49ce6a1`.
- AC5 — `bash <scratch>/cc.sh <tree> <scratch>` — `absent · exit 0` and `could not check TOOL-aPunctualBrief-1's brief row`.
- AC6 — `grep -n 'brief row' help/commit-checks.md tools/unattended/README.md` — both files state the refusal and both repairs, and `cmp` of the
  verbs template and its copy prints nothing.

Owed to the unattended suite, which did not run: its region-four block of 13 assertions, the undispatched refusal's added one and the two over
the module's fixture. The first 14 were run directly, over a clone of this build's run with the suite's names mapped onto it: green, and six of
the block's red with the module call taken out of `check_commit_message`, one red with the `--brief` verb's older compare.
