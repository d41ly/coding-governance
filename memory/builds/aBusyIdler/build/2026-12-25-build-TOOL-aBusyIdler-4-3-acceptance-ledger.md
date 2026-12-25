**Serves:** log TOOL-aBusyIdler-4
**Caused-by:** TOOL-aBusyIdler-4

# Acceptance ledger — TOOL-aBusyIdler-4, the fix pass after round 2 of the closing review

Node `a`, 2026-12-25. Observed by the builder over `f2aae168f9` and this pass's changes, before its commit. The
library does not change, so AC1, AC2 and AC4 stand on the first two ledgers and were not read again.

**Evidences:** TOOL-aBusyIdler-4

- AC3 — `read_first_commit_date` — the two older histories of its list gave `2026-01-01` and `2026-04-01` on the
  shipped library again. The renamed archive and the path with no commit were not read again.

## The acceptance of the fix brief

The block of arms was cut from `tools/unattended/check-unattended.test.sh` and run alone in a scratch repository, over
a copy of the library. The suite was not run. Each mutation changed one line of the library, and each run executed all
five assertions of the block. The fifth, which holds that git prints the signature, was green in every run.

| Library | Copy of an older file | Entered in a merge | Two parallel adds | Signed add |
|---|---|---|---|---|
| shipped | green | green | green | green |
| with `head -1` after the list of adds | green | green | RED, `2026-03-01` in place of `2026-02-01` | green |
| with `tail -1` after the list of adds | RED, `2026-02-01` in place of `2026-01-01` | green | green | green |
| walked from the oldest touch | RED, `2026-02-01` in place of `2026-01-01` | RED, nothing in place of `2026-04-01` | green | green |
| without the `log.showSignature` pin | green | green | green | RED, nothing in place of `2026-05-01` |

- The walk from HEAD, `git log --follow --diff-filter=A --format=%cs -- <path> | tail -1`, printed `2026-02-01` for the
  new path too. Neither add has a rename source.
- The history is the one the brief asks for. The list of adds held `2026-03-01` and `2026-02-01`, the merge has two
  parents, and its file differs from both sides and holds no conflict marker.
- The new arm adds 10 code lines to `tools/unattended/check-unattended.test.sh` (PINNED 2026-12-25), so its row of the
  shell-line ledger is widened by widen record 5. `FLOOR_ASSERTIONS` and `FLOOR_SHARD_1` rise by one each.

OWED until the owner types `slow suites:`: `tools/unattended/check-unattended.test.sh`, whose region 1 holds the new arm
and whose two raised floors no run has read.
Not observed here, because a builder runs no gate: `spec tokens (a spec's own names resolve)`,
`portability (shell lines only shrink)`, `shell hygiene (a fork spent on builtin work)` and `unattended kit gate`.
