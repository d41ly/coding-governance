**Serves:** log TOOL-aBusyIdler-2
**Caused-by:** TOOL-aBusyIdler-2

# Acceptance ledger — TOOL-aBusyIdler-2, the fix pass after round 1 of the diff review

Node `a`, 2026-12-25. Observed by the builder over `ec9ed4c0c3` and this pass's changes, before its commit. It answers
AC3 alone, whose case this pass extends. The other criteria stand on the first ledger, because the reader is unchanged.

**Evidences:** TOOL-aBusyIdler-2

- AC3 — `run_mirror_landed("mirror-landed-once")` — a scratch script called this one function of
  `tools/policy/check_policy.py`, with one of four readers put in the fixture's kit copy. No suite and no gate was run.
  The table counts lines of the case. PINNED 2026-12-25:

  | Reader | Lines | WRONG | Which |
  |---|---|---|---|
  | shipped | 13 | 0 | none |
  | `whole: ids.status === 0` | 13 | 2 | the clone's `cat-file blob` and `cat-file --batch-check`, each at 1 start |
  | `whole: !!doc` | 13 | 2 | the repository's two `cat-file` lines, each at 1 start |
  | the one of `a5ec060d9d`, which keeps only the landed revision | 13 | 4 | the four count lines over the repository and the kit's directory; the clone's two hold |

## The acceptance of the fix brief

- The new lines are WRONG on the scratch reader with `whole: ids.status === 0` and hold on the shipped one, as above.
- The other 11 lines (PINNED 2026-12-25) answer as before. The case of `ec9ed4c0c3` was run over the shipped reader too,
  with 0 WRONG, and each of its lines gives the same counts and verdict after the change. Only the commit ids differ.
- The review's fix alone did not work. It says that the clone's id read succeeds with no mirror. In the case it exits
  128, because the reader's kit lies outside the clone and git refuses such a path. With the counts and the second key
  only, the reader without `!!doc` still gave two starts of each form and 0 WRONG. So the wrapper answers the clone's id
  reads with exit 0, and `!!doc` alone then decides.
- Section 4's list of what no arm stages is still true: a landing during the process, and a checkout read that fails
  once. Deviations 2 and 3 name the two sentences of the spec that this pass makes untrue.

OWED until the owner types `slow suites:`: `policy fixtures` whole.
Not observed here, because a builder runs no gate: `spec tokens (a spec's own names resolve)` and the other legs guarded
by `tools/policy/`.
